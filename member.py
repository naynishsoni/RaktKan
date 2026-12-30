"""Passwordless membership for the public student project."""
import json
import os
import psycopg
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from django.core import signing
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_POST

APP = 'raktkan'
AUTH = 'https://ep-broad-sunset-bszfg4za.neonauth.c-7.ap-southeast-1.aws.neon.tech/raktkan/auth'
ORIGIN = 'https://raktkan.vercel.app'
COOKIE = '__Host-member'
KEY = os.getenv('MEMBER_SIGNING_KEY')
GROUPS = ['A+', 'B+', 'O+', 'AB+', 'A-', 'B-', 'O-', 'AB-']
@never_cache
@ensure_csrf_cookie
def page(request):
    return render(request, 'member.html')


def error(message, status=400):
    return JsonResponse({'error': message}, status=status)


def update(data):
    if data.get('group') not in GROUPS or data.get('role') not in ['donor', 'recipient']:
        raise ValueError
    if type(data.get('units')) is not int or not 1 <= data['units'] <= 10:
        raise ValueError
    return {k: data[k] for k in ('group', 'role', 'units')}


def member_data(uid, action, data):
    with psycopg.connect(os.environ['MEMBER_DATABASE_URL'], connect_timeout=8, prepare_threshold=None) as conn:
        if action == 'save':
            payload = update(data)
            conn.execute('INSERT INTO member_area.state(owner_id,payload) VALUES (%s,%s::jsonb) '
                         'ON CONFLICT(owner_id) DO UPDATE SET payload=excluded.payload, updated_at=now()',
                         (uid, json.dumps(payload)))
        elif action == 'clear':
            conn.execute('DELETE FROM member_area.state WHERE owner_id=%s', (uid,))
        row = conn.execute('SELECT payload FROM member_area.state WHERE owner_id=%s', (uid,)).fetchone()
    return JsonResponse({'signedIn': True, 'state': row[0] if row else {}})


@never_cache
@require_POST
def api(request):
    if request.content_type != 'application/json' or len(request.body) > 3000:
        return error('Invalid request.')
    try:
        data = json.loads(request.body)
        if not isinstance(data, dict):
            raise ValueError
        action = data.get('action')
        if not KEY:
            return error('Account service unavailable.', 503)
        if action == 'logout':
            response = JsonResponse({'signedIn': False})
            response.delete_cookie(COOKIE, samesite='Lax')
            return response
        if action in ['send', 'verify']:
            email = str(data.get('email', '')).strip().lower()
            validate_email(email)
            sending = action == 'send'
            otp = str(data.get('otp', ''))
            if not sending and (not otp.isdigit() or len(otp) != 6):
                return error('Enter the six-digit code.')
            route = '/email-otp/send-verification-otp' if sending else '/sign-in/email-otp'
            payload = {'email': email, **({'type': 'sign-in'} if sending else {'otp': otp})}
            req = Request(AUTH + route, data=json.dumps(payload).encode(),
                          headers={'Origin': ORIGIN, 'Content-Type': 'application/json'})
            try:
                with urlopen(req, timeout=16) as remote:
                    result = json.load(remote)
            except HTTPError as exc:
                return error('Please wait before retrying.' if exc.code == 429 else
                             ('Could not send a code.' if sending else 'Invalid or expired code.'))
            if sending:
                return JsonResponse({'sent': True})
            account = result['user']
            if not account.get('emailVerified') or account['email'].lower() != email:
                return error('Email could not be verified.', 403)
            uid = str(account['id'])
            response = member_data(uid, 'load', {})
            response.set_cookie(COOKIE, signing.dumps(uid, key=KEY, salt=APP), max_age=86400,
                                secure=True, httponly=True, samesite='Lax')
            return response
        try:
            uid = signing.loads(request.COOKIES.get(COOKIE, ''), key=KEY, salt=APP, max_age=86400)
        except signing.BadSignature:
            return JsonResponse({'signedIn': False}, status=200 if action == 'load' else 401)
        if action not in ['load', 'save', 'clear']:
            raise ValueError
        return member_data(uid, action, data)
    except (ValueError, TypeError, ValidationError):
        return error('Please check your details.')
    except (psycopg.Error, OSError, KeyError, IndexError):
        return error('Service temporarily unavailable. Please try again.', 503)
