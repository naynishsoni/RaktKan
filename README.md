# RaktKan

[Live site](https://raktkan.vercel.app) · [Interactive demo](https://raktkan.vercel.app/demo/) · [Account](https://raktkan.vercel.app/account/)

The public demo reads fictional samples. Sign in to save, update or clear a fictional donor or recipient preference. No requests are sent to real donors.

A Django blood donation platform. Recipients create blood requests and search for registered donors by blood group and distance. Donors manage profiles and donation history.

- [Donor workflows](./donors) and [recipient search](./recipients)
- [Blood banks](./bloodbanks) and [donation drives](./donationdrive)
- [Django configuration](./raktkan)

The map helps users locate potential donors. Availability and eligibility require separate confirmation.

## Local development

Use Python 3.12 in a virtual environment. Copy `.env.example` to `.env`, set a unique SECRET_KEY and configure test email credentials. Keep the file private.

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Use fictional records only. No live user database, private uploads or service credentials are included.

The optional CSV import scripts require your own local files. They are not needed for normal startup.

## Vercel deployment

The public site reads fictional donors from Neon using a read-only role. Set `PORTFOLIO_DATABASE_URL` as a sensitive variable and leave `DATABASE_URL` unset for this mode. The sample schema is in [portfolio.sql](./portfolio.sql). Run it once in an empty database as its owner before granting the demo role read access to the portfolio schema. Without a connection the unconfigured demo uses built-in examples.

### Separate development instance

Import this repository with the Django preset. Use Python 3.12 and set a unique `SECRET_KEY` and a dedicated PostgreSQL `DATABASE_URL` in the project environment. Configure the service keys in `.env.example` separately. For a custom domain set `PUBLIC_HOST` to its hostname.

Run `python manage.py migrate` from a trusted environment with the deployment settings and database selected before serving traffic. Vercel collects static assets automatically. Use external storage for persistent uploads. Use sample data only.

### Portfolio accounts

The account page uses Neon Auth email codes for registration and sign-in. Use fictional records only. For a separate deployment, replace the origin and auth URL in `member.py` and register the origin with your own Neon Auth instance. Set a unique random `MEMBER_SIGNING_KEY` and a separate `MEMBER_DATABASE_URL` as sensitive server variables. Use a PostgreSQL role with schema usage and SELECT, INSERT, UPDATE and DELETE only on `member_area.state`. The table needs `owner_id text primary key`, `payload jsonb not null` and `updated_at timestamptz not null default now()`.
