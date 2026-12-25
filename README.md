# ITDesk AI

Agentic IT support platform with a future low-poly 3D virtual agent office.

**Project lead and developer:** Pai Khun Satt · Independent portfolio project

**Current increment:** Phase 1.0 — foundation and environment setup (v0.1.0). Not a completed Phase 1 or a production system.

## Stack

React, TypeScript, Vite, Tailwind, React Router and TanStack Query; Python 3.12, FastAPI, Pydantic, async SQLAlchemy, psycopg, Alembic; PostgreSQL/pgvector (Supabase-compatible target). Node 24. Dependency lock files are committed. No model calls, authentication workflows, tickets, RAG, agents or 3D features yet.

## Local development (Windows PowerShell)

Prerequisites: Git, Node 24 LTS, Python 3.12; Docker Desktop optional. Clone from GitHub.

```powershell
git clone https://github.com/DarrenSatt/itdesk-ai.git
cd itdesk-ai
cd frontend
npm ci
Copy-Item .env.example .env
cd ../backend
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

In a second PowerShell terminal from the repository root:

```powershell
cd frontend
npm run dev
```

On macOS/Linux, use `python3.12 -m venv .venv`, `.venv/bin/python` and `cp .env.example .env` instead. No global package installation or virtual environment activation is required.

- Frontend: http://localhost:5173
- Health: http://localhost:8000/api/v1/health
- Database readiness: http://localhost:8000/api/v1/ready (503 until connected)
- OpenAPI: http://localhost:8000/docs

## Optional local database and Docker

Copy root `.env.example` to `.env`; set distinct, randomly generated URL-safe local passwords (letters/numbers are safe for interpolation in URLs). Never commit these files. Then run `docker compose up --build` from the repository root. This uses development servers only, bound to localhost. Alternatively start only the database via `docker compose up -d db` and set the backend's `DATABASE_URL` to its restricted app-role connection. A database volume is persistent; first-run role creation only runs on an empty volume. Do not apply to a production database.

To prepare pgvector on the local database, use the separate migration-owner credentials in a terminal from the root (replace the placeholder with the password in your local root .env; do not save it in Git):

```powershell
$env:MIGRATION_DATABASE_URL = "postgresql+psycopg://itdesk_migrator:YOUR_LOCAL_PASSWORD@localhost:5432/itdesk"
.\backend\.venv\Scripts\python.exe -m alembic -c database/alembic.ini upgrade head
Remove-Item Env:MIGRATION_DATABASE_URL
```

The Compose PostgreSQL bootstrap owner is a local-only superuser; it is not the runtime role. Supabase Auth, Storage, proper migration-owner permissions, private schema/RLS and role grants for business tables are subsequent work. No production data or external resources configured.

## Verification commands

```powershell
cd frontend
npm run format:check
npm run lint
npm run test
npm run build
cd ../backend
.\.venv\Scripts\python.exe -m ruff check app tests
.\.venv\Scripts\python.exe -m ruff format --check app tests
.\.venv\Scripts\python.exe -m mypy app
.\.venv\Scripts\python.exe -m pytest
```

See [foundation report](docs/phase-1.0-foundation.md) for actual execution results and pending verification. The repository is not yet licensed for third-party reuse; a licence choice remains with the project lead.

## Next

P1-01 identity/organisation/membership and RLS spike; then scoped manual ticket creation and reading, including two-tenant denial tests. Follow the Stage 1–5 design baseline in docs. No AI or virtual office until their planned phases.
