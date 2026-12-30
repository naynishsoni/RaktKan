# RaktKan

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
