# ITDesk AI coding instructions

Project lead: Pai Khun Satt. Portfolio first, business later.

## Baseline and scope
- Read the current design in docs/ (Stage 1–2 v1.2, Stage 3–5 v1.0) and the foundation report before changes. Preserve original design and record decisions/deviations.
- Read docs/development-log.md for implementation status. Phase 1 covers identity, organisations, RLS, tickets, admin and audit; P2 RAG; P3 bounded agent; P4 conditional specialist comparison; P5 real-event-driven low-poly 3D office; P6 analytics; P7 hardening/evaluation/deployment.
- Do not invent AI functionality or events. No commercial billing, live infrastructure, arbitrary commands or production access.

## Architecture
- React/TypeScript/Vite/Tailwind, React Router, TanStack Query; accessible primitives when needed. Avoid unnecessary global state.
- FastAPI modular monolith, typed Pydantic contracts, SQLAlchemy async psycopg, PostgreSQL/pgvector, Alembic. Supabase Auth and private Storage planned. All business access through API; tenant and role scope enforced server-side with private schema/RLS; never service-role tenant reads.
- Feature modules only when needed. No paid model calls until budget and policy controls exist. Use synthetic data and no secrets in Git, logs or frontend.

## Workflow
- Prefer small feature branches, concise plain English commits and focused tests. Keep main stable. Never deploy or push without explicit user authorisation.
- Frontend: npm ci; npm run format:check; npm run lint; npm test; npm run build.
- Backend: Python 3.12; pip install -r requirements.lock; ruff check app tests; ruff format --check app tests; mypy app; python -m pytest.
- Update docs with actual evidence and limitations. Do not claim live database, browser or CI checks unless observed. Do not claim Phase 1 complete until scope and negative tests pass.
