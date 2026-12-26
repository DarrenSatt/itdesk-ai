# ITDesk AI

Agentic IT Support Platform with a Virtual AI Agent Workspace • Pai Khun Satt

Phase 1 delivers manual support. Employees submit, reply to, confirm and reopen their own tickets. Technicians and organisation administrators manage all tickets and internal notes in their organisation. Only active technicians can be assigned. Managers have read-only queue access. Organisation administrators also manage access. The design documents describe later phases. No model provider is needed.

## Windows quick start

Use Node 24, Python 3.12, Docker Desktop with Compose and an isolated Supabase development project with email authentication, confirmed email addresses and asymmetric JWT signing (ES256 or RS256). Use synthetic identities. The local PostgreSQL service stores support data. Supabase Auth handles passwords. Never use a service role key in the browser.

From your existing checkout run the following once. Preserve existing local configuration.

```powershell
git fetch origin
git switch feat/phase-1-core
if (!(Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

Set POSTGRES_PASSWORD and ITDESK_APP_PASSWORD to separate random URL-safe values. Set SUPABASE_URL to the project URL without a trailing slash and SUPABASE_PUBLISHABLE_KEY to its public key. Create a confirmed synthetic administrator in Supabase Auth and put its UUID in PLATFORM_USER_ID. Allow http://localhost:5173 and http://localhost:5173/recover for sign-up and password recovery redirects. Only the configured platform user can provision an organisation. They become its initial organisation administrator.

```powershell
docker compose up -d --wait db
py -3.12 -m venv backend/.venv
.\backend\.venv\Scripts\python.exe -m pip install -r backend/requirements.lock
$ownerPassword = Read-Host "Local POSTGRES_PASSWORD"
$env:MIGRATION_DATABASE_URL = "postgresql+psycopg://itdesk_migrator:${ownerPassword}@localhost:5432/itdesk"
.\backend\.venv\Scripts\python.exe -m alembic -c database/alembic.ini upgrade head
Remove-Item Env:MIGRATION_DATABASE_URL
Remove-Variable ownerPassword
docker compose up --build
```

Open http://localhost:5173 and sign in. With no workspace, choose Create organisation. Under People, create one invitation per email and share the code privately. Recipients register, confirm their email, sign in and paste the code into Settings. Codes expire after 24 hours. Reissuing invalidates the previous code. For a walkthrough, use separate browser sessions for employee and technician. Assign the ticket, start work, reply, then have the employee confirm the fix before resolving. Refreshing the page requires signing in again because sessions are held in memory.

Health is at http://localhost:8000/api/v1/health, database connectivity at /api/v1/ready and OpenAPI at /docs. Without frontend auth configuration the startup screen appears. It is also available at /health on the frontend. The database bootstrap runs once per empty volume. Keep the same credentials for an existing volume.

## Native services

After the migration, keep only the database container running. Copy backend/.env.example to backend/.env and set DATABASE_URL for itdesk_app on localhost, SUPABASE_URL and PLATFORM_USER_ID. Copy frontend/.env.example to frontend/.env and set VITE_SUPABASE_URL and VITE_SUPABASE_PUBLISHABLE_KEY. In separate PowerShell terminals from the root run

```powershell
Set-Location backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --no-access-log
```

```powershell
Set-Location frontend
npm ci
npm run dev
```

On Linux/macOS use python3.12 and .venv/bin/python. The restricted itdesk_app role must exist before migration. For hosted development PostgreSQL, create a separate non-owner role with that name, LOGIN and NOBYPASSRLS. Keep the desk schema private. If auth.users exists during migration the profile FK is installed automatically. The server sets the authenticated actor and tenant locally per transaction. Never give application database credentials to clients. Only a single trusted Auth issuer should use a database. Access tokens remain valid until expiry, with active membership checked on every scoped request.

## Tests

Run npm run format:check, npm run lint, npm test and npm run build from frontend. From backend run .venv/Scripts/python.exe -m pytest, and use the same interpreter with -m ruff check app tests, -m ruff format --check app tests and -m mypy app.

The integration test writes to a disposable database. Follow .github/workflows/ci.yml to initialise a fresh PostgreSQL instance with pgvector, migrate, apply database/seed.sql with the test owner and set TEST_DATABASE_URL to the restricted role. Never seed a shared deployment. Seed records are database test fixtures only and grant no login. Without TEST_DATABASE_URL the integration test skips. See [development log](docs/development-log.md) for results and limitations.
