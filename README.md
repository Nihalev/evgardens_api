# EV Gardens API

Django REST API for the EV Gardens plant catalog.

## Deployment environment variables

Configure these variables in Vercel before deploying:

- `DJANGO_SECRET_KEY`: a new random secret; do not reuse the exposed repository value.
- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS=evgardens-api.vercel.app`
- `DATABASE_URL`: the Supabase PostgreSQL transaction-pooler connection string.
- `CORS_ALLOW_ALL_ORIGINS=False`
- `CORS_ALLOWED_ORIGINS`: comma-separated frontend origins.

The backend now uses Supabase PostgreSQL instead of MongoDB. Run
`python manage.py migrate` once after configuring `DATABASE_URL`.
