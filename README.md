# clyro-e2e-django-medium

A Django + React + PostgreSQL app (no Celery/Redis worker) — used as the "medium complexity" test
fixture for Clyro's Step 4 IaC-generation e2e tests: a frontend + backend + database architecture,
one step up from the single-service `clyro-e2e-django-minimal` fixture and one step down from the
full `test-app` (which adds Celery + Redis).

- `backend/` — Django + DRF API (`GET /health`, `GET|POST /products`), reads `DATABASE_URL` etc. from env.
- `frontend/` — Vite + React app.
