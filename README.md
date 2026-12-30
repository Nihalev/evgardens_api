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
- `SUPABASE_URL`: the Supabase project URL.
- `SUPABASE_PUBLISHABLE_KEY`: the public Supabase key used to validate access tokens.
- `ADMIN_EMAILS`: comma-separated emails allowed to create, edit, and delete plants.
- `EDITOR_EMAILS`: comma-separated emails allowed to create, edit, and delete plants without admin dashboard access.

The backend now uses Supabase PostgreSQL instead of MongoDB. Run
`python manage.py migrate` once after configuring `DATABASE_URL`.
Browsing is public; creating, editing, and deleting plants require a valid
Supabase email/password session.

Plant images are stored in the Supabase `plant-images` Storage bucket and plant
records include an optional `next_watering_date` reminder.

The Angular frontend reports runtime errors and sampled performance traces to
the configured Sentry project.
