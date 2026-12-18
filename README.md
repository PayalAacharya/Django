# Django Azure App Service Lab

This package contains v1 and v2 Django apps in separate folders. They are NOT Git branches yet.

## Azure App Service settings (both slots)
- Runtime: Linux Python 3.12
- Startup command: gunicorn --bind=0.0.0.0:8000 --timeout 600 config.wsgi:application
- App settings: SECRET_KEY=<long random secret>; ALLOWED_HOSTS=<your-app>.azurewebsites.net,<your-app>-staging.azurewebsites.net; ENVIRONMENT=production (or staging)
- For a real database, configure DATABASE_URL and integrate an appropriate database driver/configuration before using it. This sample intentionally uses SQLite for a quick demo and is not production-safe for persistent data.
- Mark ENVIRONMENT and DATABASE_URL as Deployment slot settings in both slots when a database is provided.
- In Deployment Center, deploy v1 to production and v2 to staging, using separate Git branches created from the folders.

## Run locally
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export SECRET_KEY='replace-with-long-random-secret'
export ALLOWED_HOSTS='localhost,127.0.0.1'
python manage.py migrate
python manage.py runserver

## Creating Git branches
Copy contents of v1/ to repository root, git add/commit and push branch v1. Replace with v2/ contents, commit and push branch v2. Avoid committing .env or secrets.
