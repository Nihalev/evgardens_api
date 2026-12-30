# evgardens_api

Django REST Framework backend for `ev-gardens`.

## Environment Variables

Copy `.env.example` to `.env` locally (or configure in Vercel Project Settings):

- `DJANGO_SECRET_KEY`: Strong random secret key for production.
- `DJANGO_DEBUG`: `False` in production (`True` only for local debugging).
- `DJANGO_ALLOWED_HOSTS`: Comma-separated allowed hosts (default: `.vercel.app,localhost,127.0.0.1`).
- `MONGODB_URI`: MongoDB connection string (falls back to local SQLite if unset).
- `MONGODB_NAME`: MongoDB database name (default: `ev-gardens`).
- `CORS_ALLOWED_ORIGINS`: Comma-separated frontend origins (default: `https://ev-gardens.vercel.app,http://localhost:4200`).

> **Important:** Rotate any previously committed MongoDB Atlas credentials and set `MONGODB_URI` in Vercel before deploying this change.

## Endpoints

- `GET /api/item/` — list all plants (JSON array).
- `POST /api/item/` — create a plant (`{ "status": "success", "data": { ... } }`).
- `GET /api/item/<id>/` — get a single plant (`{ "status": "success", "data": { ... } }`).
- `PATCH /api/item/<id>/` — partially update a plant (`{ "status": "success", "data": { ... } }`).
- `DELETE /api/item/<id>/` — delete a plant (`{ "status": "success", "data": "item_deleted" }`).
