# Backend — FastAPI

Mock-first API. Endpoints serve static data so the frontend is unblocked from hour one; swap in a real data source once the theme is known.

## Setup

```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
```

## Run

```bash
uvicorn app.main:app --reload      # http://localhost:8000  (docs at /docs)
```

## Test

```bash
pytest
```

## Endpoints

- `GET /health` — liveness probe
- `GET /api/items` — list mock items (happy path)
- `GET /api/items/{id}` — get one item, 404 if missing (error case)

## Config

Copy `.env.example` to `.env` and adjust. `CORS_ORIGINS` is a comma-separated list of allowed frontend origins.

## Deploy (Railway)

Set the start command (or rely on the `Procfile`):

```
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

Set `CORS_ORIGINS` to your deployed frontend URL.
