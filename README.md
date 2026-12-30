# RaktKan

[Live site](https://raktkan.vercel.app) · [Interactive demo](https://raktkan.vercel.app/demo/)

The public demo uses fictional examples. Filter sample donors by blood group. Accounts and requests are disabled.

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

Without the full application's DATABASE_URL on Vercel, only the public homepage and a sample interaction at /demo/ are available. No accounts or personal records are stored.
