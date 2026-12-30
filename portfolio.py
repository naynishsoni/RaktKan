import member
from django.db import connection
from django.shortcuts import render
from django.urls import path
from django.views.decorators.http import require_safe


@require_safe
def home(request):
    return render(request, "home.html", {"portfolio": True, "total_users": 6,
                  "total_donors": 4, "total_recipients": 2, "total_blood_banks": 1})


@require_safe
def demo(request):
    from geopy.distance import geodesic
    origin = (22.72, 75.85)
    samples = [("A+", 22.75, 75.87), ("B+", 22.76, 75.90),
               ("O+", 22.68, 75.82), ("A+", 23.35, 75.88)]
    if connection.vendor == "postgresql":
        with connection.cursor() as cursor:
            cursor.execute("SELECT blood_group, latitude, longitude FROM portfolio.donors ORDER BY id")
            samples = cursor.fetchall()
    group = request.GET.get("group", "A+")
    donors = [(i, g, round(geodesic(origin, (lat, lon)).km, 1))
              for i, (g, lat, lon) in enumerate(samples, 1)]
    return render(request, "portfolio.html", {"group": group, "donors": donors, "groups": sorted({row[0] for row in samples}), "live": connection.vendor == "postgresql"})


urlpatterns = [path("account/", member.page), path("api/member", member.api), path("", home, name="home"), path("demo/", demo)]
urlpatterns += [path("account/", member.page, name=label) if label.endswith(("login","register")) else path("demo/", demo, name=label) for label in ['admin_login', 'blogs', 'donation_drive', 'donor_login', 'donor_register', 'feedback', 'find_blood_bank', 'recipient_login', 'recipient_register']]
