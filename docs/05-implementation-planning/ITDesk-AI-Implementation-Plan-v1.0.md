# ITDesk AI — Implementation Plan

ITDesk AI — Agentic IT Support Platform with a Virtual AI Agent Workspace

Pai Khun Satt  
Project Lead and Developer  
Independent Applied AI Engineering and Software Engineering Portfolio Project  
22 December 2026

## Document control

| Field | Details |
|---|---|
| Document ID | ITD-DOC-005 |
| Version / status | 1.0 / Final plan; development not started |
| Stage | 5 — Implementation Planning |
| Repository | itdesk-ai |
| Author / role | Pai Khun Satt / Project Lead and Developer |
| Strategy | Portfolio-first, business-later |
| Baselines | ITD-DOC-001/002 v1.2; ITD-DOC-003/004 v1.0 [1–4] |
| Date / language | 22 December 2026 / British English |

| Version | Date | Change |
|---|---|---|
| 1.0 | 22 December 2026 | Initial phased delivery plan and checklist. |

Acknowledgement. AI assistance supported drafting. Effort, milestones and acceptance criteria are planned, not completed work.

## Contents

- 1. Executive summary and delivery strategy
- 2. Environment and first development task
- 3. Implementation phases and completion criteria
- 4. Development workflow and testing
- 5. Budget, dependencies and risk
- 6. Portfolio release checklist and next steps
- 7. References

## 1. Executive summary and delivery strategy

I will develop ITDesk AI incrementally as a demonstrable applied AI platform, starting with useful manual IT support, then evidence-grounded retrieval and one bounded agent. Phase 4 tests whether specialists are genuinely beneficial. Phase 5 adds the low-poly 3D isometric Virtual AI Agent Office, driven by actual authorised backend events, not simulated agency. Phase 6 expands monitoring and analytics; Phase 7 completes portfolio deployment and evaluation. Commercial billing, onboarding, live ITSM and production integrations are deferred. No real infrastructure access, destructive tools, autonomous credential changes or customer data.

Preserve Stage 1 effort estimates: 125–185 hours for MVP (P1–3), 335–505 hours total planned envelope, at 8–12 hours/week approximately 11–24 weeks MVP, 28–64 weeks overall. These ranges include learning, tests and integration, not fixed dates. Public portfolio release is not commercial production readiness. Phase 4 may finish earlier if no independent specialists qualify; re-estimate after each phase. Documentation Stages 6 (testing/evaluation) and 7 (deployment/maintenance) remain distinct from implementation phases.

![Phase dependencies: foundation, RAG, single-agent MVP, conditional specialist comparison, minimum SSE and 3D office, analytics, evaluation and deployment.](diagrams/05-01-roadmap.png)

*Figure 1. Delivery dependencies; security and tests run throughout.*

## 2. Environment and first development task

| Setup area | Checklist (planned, not executed) |
|---|---|
| Repository | Initialise itdesk-ai locally; preserve docs; README, licence choice, .gitignore, issues/backlog; no secrets or private data in Git. Use proposed Stage 3 layout. |
| Frontend | Maintained Node LTS selected/pinned after compatibility check; Vite React TypeScript, Tailwind, router/query library, accessible primitives; ESLint, Prettier, Vitest, Playwright. |
| Backend | Python 3.12 candidate, locked environment, FastAPI/Pydantic, SQLAlchemy async psycopg and Alembic; Ruff formatting/lint, type checker, pytest/httpx. Fake model/provider adapters in tests. |
| Data | Local Supabase-compatible Postgres/Auth/Storage, pgvector extension; separate migration owner and restricted app/worker roles; two synthetic organisations, memberships and demo fixtures. |
| Configuration | .env.example names only; VITE_API_BASE_URL/publishable Auth config; backend DB URL, auth issuer/audience/JWKS, storage secret, model key/model IDs, limits. Separate dev/test/deploy secrets; no real model until quotas enforced. |
| CI and containers | Docker/Compose for reproducible dependencies, GitHub Actions for lint/types/tests, empty/upgrade migration, security checks and build; pinned packages, restricted CI permissions. Deployment P7 only. |

**First work item P1-01:** create local project scaffold and reproducible development environment, then implement the smallest vertical slice: sign in as a synthetic member, create and read one own ticket through FastAPI and verify a second organisation cannot access it. Start schema/RLS and permission tests before UI expansion. No AI dependencies needed for this slice. Proposed initial budget 8–12 hours within Phase 1 estimate. Completion: fresh documented setup, passing migration, auth and two-tenant tests; do not claim completion until verified.

## 3. Implementation phases and completion criteria

Each phase has a small backlog and runnable increment, including tests, least privilege, accessibility and failure handling. Use AC-/TC-ID and AC-E/TC-E from Stage 2; group IDs retain constituent meaning. No formal approval gates. A failed criterion creates a tracked defect or documented scope/tuning decision, not a fabricated pass.

### 3.1 Phase 1 — Foundation (45–65 hours)

- Scaffold/configure repo, CI and local services (8–12h); identity, organisation/membership and RLS/migrations (14–20h); portal, ticket routes/status/conversations and assignment (15–21h); tests/accessibility/audit (8–12h).
- Dependency: reviewed Stage 3 identity, schema and environment choices. Deliver manual ticketing, scoped admin settings and audit/history. Employees own tickets; eligible staff route, verify, resolve, close/reopen; invalid transition denied.
- Complete when role/tenant fixture workflows pass (FR-01–03, FR-14-01/03/05, SEC-01–03); direct guessed IDs and revoked membership denied, profile/invites/recovery and manual fallback demonstrable. Baseline manual API p95 ≤2s measured under specified test.

### 3.2 Phase 2 — RAG (40–60 hours)

- Build quarantine/storage, private versions, bounded parser and durable job (12–18h); chunk/embed/pgvector, permission-aware retrieval (12–18h); knowledge UI and deterministic rag_workflow cited draft (8–12h); labelled fixture/evaluation iteration (8–12h).
- Dependency: Phase 1 authorisation and transactions. Deliver TXT/Markdown/text PDF synthetic uploads, readiness/failure, re-index/version/delete, current citations and abstention. Establish usage reservations before any paid model/embedding requests.
- Complete with end-to-end evidence retrieval and version/ACL/deletion negative tests (FR-04–05, AIR-01–05, SEC-04/10); evaluate AC-E04–07, report retrieval and generation failures separately. No agent identity for deterministic workflow. Freeze dataset split before tuning.

### 3.3 Phase 3 — Single AI Agent and MVP (40–60 hours)

- Controller/checkpoints and model adapter (10–14h); safe typed tools/fixtures and policy limits (10–15h); review/expiry/stop, manual fallback and activity timeline (10–15h); evaluation, usage/dashboard/notices and regression (10–16h).
- Dependency: Phase 2 evidence and ACL; implement run/event/audit/usage schema as designed, job fencing and replay-safe ID foundation. Demonstrate different observations change next decision. Keep optional tools disabled until tested.
- Complete with one bounded agent, 5 attempts/8 steps/60s active/£0.10 per run, £2/day and £50/month admission caps; review and explicit cancellation, correct terminal events distinct from ticket outcomes; compare manual/RAG/agent, AC-E01–13/17–21 as applicable. Zero successful unauthorised actions in defined tests. If targets miss, record failures and remediate before claiming MVP meets baseline. Manual ticket operations survive model failure.

### 3.4 Phase 4 — Conditional Multi-Agent Orchestration (45–65 hours)

- Compare same frozen cases and resource envelope (12–18h); if justified, implement narrow delegation/handoff, shared budgets and isolation (18–27h); comparison, failure/retry and event tests (15–20h).
- Dependency: completed single-agent baseline and metrics. Use supervisor/rules, triage, retrieval, diagnosis, drafting and quality functions; do not automatically instantiate six independent agents.
- Complete with documented comparison (AC-E22: ≥5 pp correctness/completion, no critical safety regression, latency/cost ≤1.5× absent documented justification). If threshold unmet, retain one agent and deterministic labelled services; record decision and skip unnecessary implementation. Phase 5 still proceeds.

### 3.5 Phase 5 — Low-poly 3D Virtual AI Agent Office (70–110 hours)

- Implement minimum snapshot/fetch SSE, replay/dedupe/authorised projection and controls first (14–22h); original low-poly environment/workstations/camera (14–22h); six written role asset variants, common rig/clips and licence checks (18–30h); selection/inspection, event-driven states, list fallback/reduced motion (14–22h); responsive profiling/asset failure tests (10–14h).
- Dependency: Phase 3 durable events, Phase 4 comparison decision (not six agents). React Three Fiber/Three.js/Drei, GLB/glTF. Use genuine agent IDs; role assets navy supervisor, light blue triage headset, purple knowledge glasses, grey diagnostic hoodie, green resolution and amber/orange QA clipboard. Shared geometry/rig, optional Blender/Meshy AI/Mixamo only with clear rights.
- Complete FR-10, FR-11-04–06, NFR-17: backend-authoritative state, actual assignment/retrieval/tools/handoff/review/outcome cues, disconnect stale, no fake conversations; camera reset, responsive list accessible; AC-E14–16/23 (p95 sync ≤1s, state ≥99%, recovery ≥99.5%, p95 frame ≤33.3ms, ≤10 MB, readiness ≤12s specified conditions). No animation delays actual work.

### 3.6 Phase 6 — Real-time Communication and Analytics (35–55 hours)

- Extend real activity history, filters, connection/replay diagnostics (12–18h); cohort metrics and usage/cost reconciliation (13–21h); dashboards, reporting and load/regression (10–16h).
- Dependency: minimum event delivery already implemented P5. No fictional communication or duplicate cost. Separate verified AI-assisted/human resolutions, escalations/errors, token counts/unknown costs and durations.
- Complete FR-11-10, FR-12-07/09 Should and related dashboard features; independent fixture totals match, gap replay/revocation and 20 runs/10 clients benchmark recorded. AC-E14–18 regression.

### 3.7 Phase 7 — Security, Evaluation and Portfolio Deployment (60–90 hours)

- Repeat whole security/adversarial and AI held-out suite; fix defects (20–30h). Accessibility, performance and recovery/rollback (15–22h); deploy synthetic demonstration, monitoring and config verification (15–23h); portfolio README, visuals, video and limitations (10–15h).
- Dependency: previous phase criteria and budget. Use Vercel static SPA, Render Docker service and Supabase provisional, maintain manual readiness during provider failure. Backup restore target RPO ≤24h/RTO ≤4h, 24h manual availability ≥99%, p95 manual ≤2s; verify restrictions and CI. Record results, denominators, failures and unresolved defects. No production certification or real customer pilot.

## 4. Development workflow and testing

Use main stable, short feature/fix branches (e.g. feat/p1-ticket-create); concise Conventional Commits (feat, fix, test, docs, refactor). Issue per vertical feature: requirement IDs, acceptance evidence, priority, estimate, dependency and status. Merge after lint, type checks, unit, security/integration and relevant browser tests; avoid long-lived branches. Keep migrations numbered/reviewed, test clean and upgraded databases; compatible rollback or forward-fix after backup. Tag v0.1 foundation, v0.2 RAG, v0.3 MVP, v0.4–0.6 post-MVP increments (record skipped optional specialists), v1.0 portfolio release after evaluation; no invented releases.

Regression throughout: two tenants/roles, input limits, RLS, storage/retrieval isolation, budget/concurrency/review/cancellation, duplicate events, provider outage. Stage 4 dataset 300 labelled tickets, ~50 docs, separate 80 adversarial, 180/60/60 grouped split; freeze held-out configuration and report all AC-E01–23, including limitations. Security failures block affected behaviour; disable unsafe feature and track defect. Update docs/ID traceability, backlog and decision notes for material changes.

## 5. Budget, dependencies and risk

Normal £15–£50/month (cap £50), £2/day AI development and estimated £0.10 model/run, 80% warning; reserve infrastructure, tokens and unknown charges before calls. Stage 3 illustrative £18.88/month with contingency, not actual bill. Optional assets £0–£60 one-off, exceptional evaluation £50–£100 only documented revised scope. Keep paid APIs off in routine CI; use fake fixtures, sample runs then full evaluations. Recheck official pricing/terms before subscribing. Time and hardware 8–12h/week, ordinary laptop/integrated graphics; validate parser isolation, Supabase role/JWT refresh, provider access, data retention, hosting stream recovery, asset licences, real rendering performance and independent feedback availability. If a dependency fails, record alternative and requirement impact; never widen scope silently.

## 6. Portfolio release checklist and next steps

- Public repository with no credentials, private data or unlicensed assets; README with architecture, stack, installation, synthetic seed and safe demo instructions.
- Working deployed demonstration: manual tickets, grounded RAG, bounded agent plus human review, actual event timeline and Phase 5 office with accessible fallback; specialist decision explained.
- Technical diagrams, test/evaluation report with model/prompt/config versions, denominators, observed scores, latency, cost and known failures; screenshots and demonstration video produced only after implementation.
- Threat model, permission/security tests, synthetic-only and provider/hosting limitations, known issues, restore/rollback and future improvements.
- No billing, onboarding, paid plans, enterprise ITSM or production access until portfolio release reviewed; before real customer pilot obtain privacy/security/legal review.

Next action: P1-01 only after reviewing the documentation. The three design/planning documents establish a development baseline, not application implementation. Stage 1 and Stage 2 remain unchanged.

## 7. References

[1] Pai Khun Satt (2026). ITD-DOC-001 Product Discovery v1.2, 22 December. Internal baseline.

[2] Pai Khun Satt (2026). ITD-DOC-002 Requirements Specification v1.2, 22 December. Internal baseline.

[3] Pai Khun Satt (2026). ITD-DOC-003 System Architecture and Technical Design v1.0, 22 December. Internal baseline.

[4] Pai Khun Satt (2026). ITD-DOC-004 AI Engineering Design and Evaluation v1.0, 22 December. Internal baseline.
