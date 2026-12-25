# ITDesk AI development log

25 December 2026 • Pai Khun Satt

| Increment | Work and evidence | Remaining checks |
| --- | --- | --- |
| 1.0 | Reused the Vite and FastAPI foundation, lockfiles, health and readiness endpoints. Rebuilt the frontend and started both services. Updated Compose configuration. | Docker Desktop and Windows startup. |
| 1.1 | Added Alembic revision 0002, seven private tables, forced row policies, indexes, foreign keys and local fixtures. Applied it to disposable PostgreSQL 19 after stamping the prior vector revision. Checked row visibility and denied a direct membership write. | Local test server lacks pgvector. CI is configured for the full migration on PostgreSQL 16. |
| 1.2 | Installed PyJWT with cryptography and supabase-js. Added JWT issuer, audience, key and expiry checks, Login and in-memory sessions. Tested rejection of expired and invalid tokens. | Hosted registration, email links, recovery, refresh and sign-out require a Supabase development project. |
| 1.3 | Added workspaces.py and People.tsx for provisioning, profiles, one-time invitations, member access and audit search. Tested wrong email, replay, revocation and role escalation. | Invitations are shared manually. No mail delivery service. |
| 1.4 | Installed lucide-react. Added App layout, scoped statistics and recent tickets. Checked empty state and mobile overflow at 390px in Chromium. | Broader keyboard and Firefox coverage. |
| 1.5 | Added tickets.py and Tickets.tsx for assignment, search, paging, internal notes, confirmation and history. Verified invalid changes, versions, manager access, employee isolation and reopening. | List uses page numbers instead of Stage 3 cursor pagination. Concurrent updates can move rows between pages. |
| 1.6 | Ran 7 backend and 8 frontend tests, lint, formatting, type checks and build. Fixed a row-lock issue and mobile overflow. Chromium used a temporary synthetic issuer with signed tokens and live FastAPI/PostgreSQL for employee creation, technician search, assignment, reply and admin listing. API tests covered the remaining lifecycle. | No hosted identity verification, sustained latency benchmark or production readiness claim. Starlette warns about the HTTPX test client. |

The approved statuses include Assigned, Awaiting requester and Escalated. Organisation admins have membership and audit access without automatic ticket content access. The dashboard counts visible records only. Validate the remaining Phase 1 gates before starting retrieval work.
