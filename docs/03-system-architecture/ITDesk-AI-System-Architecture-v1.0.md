# ITDesk AI — System Architecture and Technical Design

ITDesk AI — Agentic IT Support Platform with a Virtual AI Agent Workspace

Pai Khun Satt  
Project Lead and Developer  
Independent Applied AI Engineering and Software Engineering Portfolio Project  
22 December 2026

## Document control

| Field | Details |
|---|---|
| Document ID | ITD-DOC-003 |
| Version / status | 1.0 / Final design baseline; not implemented |
| Stage | 3 — System Architecture and Technical Design |
| Repository | itdesk-ai |
| Author / role | Pai Khun Satt / Project Lead and Developer |
| Strategy | Portfolio-first, business-later; prospective UK SMEs and internal IT teams |
| Baselines | ITD-DOC-001 and ITD-DOC-002 v1.2 [1,2] |
| Date / language | 22 December 2026 / British English |

| Version | Date | Change |
|---|---|---|
| 1.0 | 22 December 2026 | Initial technical design; implementation and evaluation pending. |

Acknowledgement. AI assistance supported drafting, source checking and diagram preparation. Design choices and cost estimates are not measured results.

## Contents

- 1. Executive summary and architecture strategy
- 2. Technology selections
- 3. System boundaries and modules
- 4. Frontend design
- 5. Logical database and isolation
- 6. API contracts
- 7. RAG and agent execution
- 8. Durable events and real-time delivery
- 9. Phase 5 Virtual AI Agent Office
- 10. Security and deployment
- 11. Decisions, traceability and open questions
- 12. References

## 1. Executive summary and architecture strategy

ITDesk AI will be a modular monolith: a React portal, one FastAPI application and bounded background execution using the same codebase, with PostgreSQL as the durable authority. Phases 1–3 deliver manual ticketing, permission-aware RAG and one model-directed agent using synthetic read-only tools. Phase 4 evaluates specialists rather than assuming six agents. Phase 5 adds a modular 3D operational view; Phase 6 extends reporting. Phase 7 hardens and demonstrates the portfolio. Commercial onboarding, billing, live infrastructure, arbitrary commands and destructive actions remain excluded.

A synchronous monolith alone risks losing long processing when connections close; independently deployed microservices add networking, secrets, tracing and operational cost. The selected design retains modular transactions and durable database jobs, independently scalable later without early service proliferation. Identity and model APIs are external dependencies. The manual path depends only on identity, API and database, not model, worker, renderer or streaming availability. Cover outages with explicit errors and retries, never invented completions.

![C4 system context: employees, support staff and administrators interact with ITDesk AI; external identity, models and synthetic fixtures.](diagrams/03-01-context.png)

*Figure 1. C4 system context; synthetic infrastructure is a logical dependency, not an external network.*

## 2. Technology selections

Selected means a design baseline for implementation, not a verified compatibility result. Pin maintained versions after Phase 1 environment checks; review licences and dependency security. Conditional items require experiments.

| Layer | Selected / provisional choice and trade-off |
|---|---|
| Portal | React, TypeScript, Vite, Tailwind; Radix/shadcn-style accessible primitives selected provisionally (validate keyboard behaviour). React Router, TanStack Query for server cache, local React state for UI; no global state framework unless needed. Alternative Next.js adds server rendering not needed for private workspace. |
| API | Python 3.12 candidate, FastAPI, Pydantic v2, SQLAlchemy 2 and Alembic. Typed contracts and migrations; synchronous DB sessions in bounded threads or an async driver with explicit transaction lifetimes. Select one approach after integration spike (prefer async psycopg). |
| Work | PostgreSQL durable jobs, limited async executor and isolated parsing subprocess. Avoid Redis/Celery until throughput or memory requires separate worker. |
| AI | Explicit bounded state machine, OpenAI Responses adapter (configurable provider); Pydantic actions/output; LangChain integrations optional if useful. LangGraph conditional if checkpoint/branch complexity warrants it [3]. No framework owns policy. |
| Data | Supabase managed PostgreSQL, pgvector, Auth, private Storage; local Supabase-compatible stack. Self-managed PostgreSQL/identity alternative adds maintenance. Exact cosine search first; FTS/hybrid benchmark, ANN later [4]. |
| Models | Initial candidate GPT-6.1 Terra, text-embedding-3-small (1536 dimensions); alternatives and actual evaluation in Stage 4. No training. |
| Rendering P5 | Three.js, React Three Fiber (R3F), Drei; GLB/glTF, shared rigs and clips. CSS/Canvas list alternative works independently. Blender optional; Meshy AI/Mixamo subject to provenance and commercial licence checks. |
| Operations | Docker, GitHub, GitHub Actions, Vercel static SPA and Render Docker service provisional hosting; structured logs/DB metrics first, redacted LangSmith optional. No second paid service until needed. |

![C4 containers: browser, API, executor, PostgreSQL, identity, storage and model provider.](diagrams/03-02-containers.png)

*Figure 2. C4 containers; API and executor initially share a deployable application, not a synchronous request.*

## 3. System boundaries and modules

All business writes pass through FastAPI. Routers authenticate, parse Pydantic contracts and delegate to services. Domain functions enforce state transitions, permission predicates and policy; repositories take explicit authorisation context and transaction, not raw client IDs. Adapters handle provider exceptions and translate results. No UI calls vector data, model or diagnostic routes directly.

| Module | Responsibility and dependency |
|---|---|
| identity / organisations | Verify identity; resolve current membership, role, ticket/doc scope; provisioning, settings, recovery and deactivation; separate platform metadata. |
| ticketing | Ticket transitions, assignment, conversation, confirmation, history and manual fallback. Review evidence is not proof of resolution. |
| knowledge / ingestion | Quarantine, version, extract, chunk, embed and publish; job status and deletion; RAG reads only ready permitted versions. |
| agent / policy / tools | Controller loads scoped ticket, validates proposed action, reserves limits, executes registered synthetic reads, commits observation, draft or review. |
| reviews | Reviewer, policy version, expiry and outcome; resume once after revalidation or transfer to manual support. |
| events / operations | Atomic canonical events, redacted audit, scoped projection, notices, budget ledger, cohort-based dashboard. |
| adapters | Auth verification, DB/Storage, embedding/model clients, synthetic fixtures, logging and clock; substitutable fakes. |

![Component architecture showing routers, policy, domain services and adapters.](diagrams/03-03-components.png)

*Figure 3. Component responsibilities and dependencies.*

Job records are written in the initiating transaction. Executor claims eligible work with row locks and SKIP LOCKED, commits a lease and fencing token, then performs bounded I/O outside the transaction. Workers renew leases; every checkpoint checks token, current policy and cancellation. Lease expiry permits safe ingestion retry; ambiguous model dispatch is reconciled or fails/escalates rather than blindly retrying. Idempotency keys and unique attempts prevent duplicate durable effects. Use one active run per ticket initially. Separate manual request pool, ingestion pool (one concurrent parse initially) and agent pool (two initial slots, provisionally tune), queue admission limits and bounded DB connections. Backpressure returns a retryable 429/503; 20-run test exposes queuing and tuning needs. No blocking parsing on the request loop.

## 4. Frontend design

| Routes (within /org/:orgId) | View, access and phase |
|---|---|
| /login, /recover, /invite (outside workspace) | Auth provider sign-in/out and invitation recovery; P1. |
| /dashboard, /tickets, /tickets/:id, /tickets/new | Own employee tickets or authorised queues; assignment, category/priority, replies, manual transitions; P1. |
| /settings/members, /settings/policy, /settings/audit | Admin-scoped organisation settings; policy/budget/audit P1–3, no private ticket content by default. |
| /knowledge, /knowledge/:id | Manager/administrator/delegated technician; document status, version, search and delete; P2. Authorised employee guidance only; P2 ticket evidence/recommendation panel. |
| /tickets/:id/assist, /reviews, /activity | Scoped technician/request-help paths; source links, human review, timeline/draft/errors/stop; P3. |
| /office, /analytics | Manager/scoped staff; lazy-load 3D office P5, advanced analytics P6; accessible standard list remains. |

Auth SDK manages short-lived access tokens and refresh; prefer memory storage and secure refresh mechanism after threat review, avoid custom persistent token store. Route guard checks resolved membership; server checks every request. Switch tenant by aborting requests, stream and clearing query/projection caches. Query keys include org and principal; invalidation on update; optimistic UI only reversible drafts, never policy or run completion. Reusable semantic forms, status labels, citation cards, review dialog, confirmation, loading/error/empty states. Use screen-reader announcements judiciously, keyboard/focus management, text alongside colour; WCAG 2.2 AA target [5], not certification. Test Chromium/Firefox desktop and specified mobile viewports.

## 5. Logical database and isolation

All IDs UUID except sequences; timestamps UTC timestamptz, mutable records include created_at/updated_at and integer version for optimistic concurrency. Shorthand T means org_id NOT NULL plus id, composite PK (org_id,id). FK references scoped parent (org_id,id) and actor (org_id,user_id) when tenant-owned. SQL types below logical, not migration code. Use constrained enums/checks; never trust UUID secrecy.

| Table / key | Essential fields and integrity constraints |
|---|---|
| profiles (user_id PK) | Auth user UUID unique FK to auth.users; display_name, active; no passwords. |
| organisations (id PK) | name, active, policy_version, allowed_tools, budget limits, stop flag, retention settings, event_cursor bigint; caps constrained by global config. |
| memberships (org_id,user_id PK) | FKs org/profile; role employee/technician/manager/org_admin, active; delegated permissions; unique invitation per identity/tenant. Platform role separately scoped in private metadata. |
| tickets (T) | requester_id, assignee_id nullable membership FKs; category, priority, status, subject, description, verified_by/at, resolution_summary, version; active run uniqueness separately. |
| ticket_messages (T) | ticket_id FK, author_id or run_id, visibility (requester/internal), kind, body, at; validate origin; append-only, sanitised. Assignment/history changes audit events. |
| knowledge_documents (T) | title, owner_id, allowed_roles / member ACL, active_version_id nullable same-document FK, deleted_at; draft visible only to uploader/admin. Default deny; ready access requires current permission. |
| document_versions (T) | document_id FK, version_no unique per document, object_key unique, mime, bytes, SHA256, status queued/processing/ready/failed/deleted, error_code; parser/embedding versions. |
| document_chunks (T) | version_id FK, ordinal unique per version, text, locator (page/heading/offset), hash, embedding vector(1536), embedding_model, search_tsv; publish only complete compatible generation. |
| agent_runs (T) | ticket_id, initiator_id, agent_definition_key, parent_run_id nullable (P4), status, checkpoint JSONB typed, model/prompt/policy versions, steps, tool_attempts, active_ms, reserved/spent GBP numeric, cancel_requested, idempotency_key, last_run_seq; partial unique active root per ticket. |
| agent_events (T) | run_id, ticket_id, agent_key, instance_id, run_seq, org_seq, type, occurred_at, schema_version, safe_payload, correlation_id; unique (org_id,run_id,run_seq), (org_id,org_seq). Availability events may omit run/ticket/run_seq; require instance_id and type-specific payload. |
| tool_executions (T) | run_id, attempt_no unique/run, name, validated restricted args and result summaries, policy outcome, latency, status, idempotency reference. |
| human_reviews (T) | run_id, reason, state pending/resumed/handed_off/expired, requested_at, expires_at, reviewer_id, decision, decision_reason, policy_version, scope fingerprint; one pending per run. |
| audit_events (T) | actor type/id, action, resource type/id, outcome, safe reason, correlation_id, timestamp; append-oriented; avoid secrets or raw model text. Platform/global metadata separate. |
| usage_records (T) | run_id nullable for ingestion/query, attempt_id unique, operation, model/rate_version, input/output/embed tokens, estimated/actual GBP, reservation/status, charged_at; unknown distinct from zero. |
| request_keys | PK (org_id,principal_id,operation,key_hash); request_hash, response resource/status, expiry; transactionally bind idempotent commands, reject changed body. |
| jobs (T), notifications (T) | Job kind, typed target ID, state, available_at, lease_until, fence, attempt, unique scope/key; validate target FK by kind. Notice recipient membership, resource, type, read_at, safe label. |

![Logical ERD with one-to-many ownership, membership, tickets, documents, runs and operational records.](diagrams/03-04-erd.png)

*Figure 4. Logical ERD; all tenant children inherit organisation ownership; composite FKs and fields in the catalogue refine the diagram.*

Use indices on (org_id,status,updated_at), (org_id,assignee_id,status), membership (user_id,active), document/version/chunk links, (org_id,org_seq), review expiry, job availability/lease and usage charge date. Exact distance within filtered allowed set; GIN FTS if warranted, HNSW only if measured. Composite document/version constraints prevent active pointer to another document. DB transaction locks ticket/run on transition; version precondition rejects stale changes. Check status reason and verified_at for resolution. Closure only human-verified; lifecycle Open → Assigned → In progress ↔ Awaiting requester/Escalated → Resolved → Closed; authorised reopen/reassignment returns to work. Agent terminal independent.

Use private app schema, no direct anonymous/authenticated table or vector grants. Migrations separate owner role; app/executor roles non-owner, no BYPASSRLS, FORCE ROW LEVEL SECURITY (RLS). In each transaction set trusted, transaction-local principal/org context after membership lookup; RLS default-deny and checks active membership plus per-resource policy (ticket requester/eligible queue, document ACL, run/ticket visibility, audit/usage permissions). Apply WITH CHECK; pooled connections reset context at transaction end. Narrow privileged bootstrap only resolves membership from verified subject; test policies with direct app role. Supabase secret/service_role bypasses RLS [6]; never use it for tenant reads. Storage adapter uses server-only credentials limited to intended bucket where possible; policy-checked opaque keys and short-lived signed download if needed; never public bucket. Agent impersonates only starting scope narrowed by tool policy, revalidated every dispatch; reviewer's decision does not widen scope. Global job claim uses restricted metadata-only function; work then uses tenant scope. Composite constraints, RLS and service checks complement each other, not substitutes.

Deletion revokes version ready pointer and retrieval access transactionally, purges derived text/vector and queued object deletion; cancel affected runs/revalidate citations. Proposed demo retention: 30 days run/tool/event details, 90 days tickets/audit after closure, 30 days expired review; configurable subject to constraints, anonymise audit identifiers as appropriate. Purge or restore only under authorised maintenance; no stale backups re-exposed. Agent roles are versioned configuration initially; specialist definitions/parent-child links P4 conditional, richer analytics P6 via views; subscriptions deferred. Alembic reversible expand/contract changes; backup, test empty/upgrade databases, avoid destructive rollback.

## 6. API contracts

Base /api/v1; workspace-qualified paths below use /orgs/{org_id}. Auth provider owns password/email recovery; API verifies JWT signature, issuer, audience, expiry and active membership; client never supplies trusted role. JSON UTF-8, UUIDs, ISO UTC times; cursor pagination limit ≤100; validate all strings, enums, sizes and unknown fields. Idempotency-Key for create upload/run/ticket; bind to subject/org/operation/body hash; repeat same returns original, mismatch 409. If-Match version on mutations. Representative request → response; no unrestricted diagnostic endpoint.

| Method and path | Permission / contract |
|---|---|
| GET /me; GET /orgs | Authenticated; profile and active memberships only. Auth invite/login/logout/recovery through SDK; POST /orgs (platform provision), POST /orgs/{org}/invitations, PATCH /members/{user} (admin), PATCH /settings (admin); invite email, role → scoped membership/settings version. |
| POST /tickets; GET /tickets; GET /tickets/{id} | Employee or staff with scope; {subject,description} → 201 {id,status:"open",version:1}; filters category/priority/status/assignee; own versus authorised queue. |
| PATCH /tickets/{id}; POST /tickets/{id}/messages | Technician scoped classification/assignment; fields category, priority, assignee_id, version; message {body,visibility} → 201; employee own visible replies only. |
| POST /tickets/{id}/transition | Allowed actor {target,reason,verified_outcome?} → {status,version}; explicit human confirmation, reject illegal transitions and AI closure. |
| POST /documents; GET /documents; GET /documents/{id} | Admin/delegated technician uploads multipart {file,title,acl}; 202 {id,version_id,status:"queued"}; list/status scoped. POST /documents/{id}/versions same contract; POST /documents/{id}/reindex (202); DELETE /documents/{id} (204, revoke first). |
| POST /knowledge/search | Permitted principal {query,k<=5} → {sources:[source_id,version_id,locator,snippet,score], insufficient_evidence}; permission-filtered, no raw embeddings. |
| POST /tickets/{id}/rag-runs | P2 scoped evidence-grounded answer job; {goal?} → 202 {id,status:"assigned",ticket_id}; same run record with agent_definition_key rag_workflow, labelled deterministic workflow, not an independent agent. |
| POST /tickets/{id}/runs | Technician scoped or permitted employee request-help (server policy); {goal?} → 202 {id,status:"assigned",ticket_id}; only allowed agents; reject stopped/duplicate/over-budget. |
| GET /runs/{id}; GET /runs/{id}/events; POST /runs/{id}/cancel | Eligible scoped requester/staff; safe state/seq/counters/result, paged events; authorised staff stop {reason} → 202 {cancel_requested:true}; never report cancelled before confirmation. |
| GET /reviews; POST /reviews/{id}/decision | Eligible technician/manager; {decision:"resume" or "handoff",reason,version} → outcome; expiry, policy and scope recheck. Override human recommendation stored separately; no write tools become enabled. |
| GET /activity/snapshot; GET /activity/stream?after=cursor | Authorised role/resource projection {cursor,runs}; SSE event/cursor protocol §8. Stream P5, timeline P3. |
| GET /analytics?from=&to=; GET /notifications; PATCH /notifications/{id} | Scoped cohort totals, elapsed times, usage/errors, notices recipient only; define numerator/denominator, dates and N/A. P3 basics/P6 advanced. |
| GET /audit; POST /operations/stop; POST /operations/restart | Org admin or delegated manager stops tenant; restart only authorised after reconciliation; global stop separately platform-scoped at /api/v1/platform/stop and /restart; no tenant data. Audit metadata redacted; no ticket content implied. |

Return 400 invalid syntax, 401 missing/expired identity, 403 unauthorised action, 404 inaccessible or absent resource (indistinguishable), 409 transition/version/idempotency conflict, 413 size, 422 schema, 429 quota, 503 dependency unavailable. Envelope {error:{code,message,correlation_id,retryable}}; no stack trace. Health endpoints expose coarse liveness/readiness only; model health separate from manual readiness.

## 7. RAG and agent execution

Uploads TXT/Markdown/text-extractable PDF ≤10 MB provisional, validate type/magic, size and parser limits; quarantine private, no embedded content execution, no OCR or archive. Use resource-limited child process stripped of secrets, no external fetch; require isolated network-denied runtime for untrusted uploads or restrict deployed demo to vetted synthetic fixtures until available. Extract page/heading locators, normalise, chunk procedural units, embed asynchronously; atomic publish of ready version only after complete indexing, failure status and retry. Search permitted ready versions before ranking; top five context candidates, deduplicate, context budget; recheck citations against scope/current version immediately before publication. P2 uses the deterministic rag_workflow run type for a single evidence-grounded drafting call and manual handoff; it shares run/status/usage limits and does not surface as an independent agent. Stage 4 tunes chunking/retrieval and confidence; no-answer or conflict escalates.

![RAG ingestion and query pipeline; publish ready vectors, filter then rank, select context, validate citations.](diagrams/03-05-rag.png)

*Figure 5. Document and retrieval architecture.*

One bounded agent chooses typed actions based on observed information; controller, not model, authenticates tools. Registry entries define schema, policy, result/error, timeouts and sanitised event. Model can propose read tool, recommendation or human review; cannot execute writes, set budget or close tickets. Persistent checkpoint includes evidence IDs, sanitised observations, remaining limits, policy/model/prompt versions, next action; no hidden reasoning. High-risk cases bypass routine investigation. Human review releases worker and resumes only eligible verified checkpoint; expiry hands off. Stage 4 specifies contracts.

![Bounded agent workflow with policy, retrieval, model-directed tool loop, review and terminal event.](diagrams/03-06-agent.png)

*Figure 6. Execution lifecycle (each dispatch subject to policy, deadline and cancellation).*

Maximum five tool attempts (including denials/retries), eight workflow/model steps, 60 seconds active processing (exclude human wait; record queue separately and report end-to-end), estimated £0.10 model/run, £2/day AI development and £50 normal-month overall. Parent/children share limits. Reserve worst-case provider charge atomically in usage ledger before dispatch, reconcile actual charges/unknown outcomes; monthly infrastructure reserve also counted. Serialize budget admission using transaction-scoped advisory locks in fixed order (global then tenant), UTC day/month totals including outstanding reservations; test concurrent starts. Limit job admissions and allocate manual connection capacity separately. Lower organisation cap and warning at 80%. Explicit stop prevents new dispatch, cooperatively cancels in-flight, records uncertainty until reconciled. Terminal failure leaves manual support; AI Completed means investigation output, never ticket resolved.

## 8. Durable events and real-time delivery

HTTP polling adequate for P3 timeline but inefficient for ≤1s P5 target. WebSocket supports bidirectional messages but increases auth/recovery complexity; choose SSE over authenticated fetch (Bearer header, parse event stream, explicit reconnect) plus REST for controls. Native EventSource reconnects using event IDs [7] but cannot conveniently attach bearer headers; no tokens in URLs. Keepalive heartbeat ≤10s provisional; direct backend TLS, disable buffering, limit clients, handle host timeouts.

| Canonical field | Meaning |
|---|---|
| event_id, schema_version | UUID; versioned payload and type allowlist. |
| org_id, org_seq, run_seq | Tenant, transactionally allocated monotonically increasing cursor, per-run sequence. |
| run_id, ticket_id, agent_key, instance_id, correlation_id | Actual scoped runtime/task identities. |
| type, occurred_at, safe_payload | Server time, state transition or activity, safe summaries, counts, evidence references, duration, cost status. |

Write run state, event and usage/audit links in same transaction; allocate org_seq by updating organisation row under lock so commit order is cursor order; no long I/O under lock. Example types run.assigned/planning/working, retrieval.started/finished, tool.started/result/denied, handoff.delivered (P4 only), review.requested/decided, run.completed/failed/escalated/cancel_requested/cancelled, usage.recorded. Record agent.available/unavailable only for actual configured runtime capability with a current worker heartbeat and scoped policy; availability events have no ticket/run and no run_seq. Each active run identifies its actual claimed instance, even if the same agent definition handles several runs. Never infer an idle character from an absent event. Stale is client overlay, not backend success. Redact before persistence; never emit private reasoning, raw credentials or unscoped content.

Snapshot reads state and committed high-water cursor in one consistent transaction. Stream scans events > cursor in order (proposed ≤250ms poll of log initially, indexed batches), applies permission filters per event, sends eligible events and scanned-through cursor watermark even for filtered gaps. Keep client last applied cursor and event IDs; if reconnect, send last acknowledged cursor, deduplicate, apply per-run increasing seq; a gap in authorised run, schema mismatch or expired replay window triggers new snapshot (filtered org gaps normal). Retain event log within configured window; server rejects cursor ahead/too old with reset. Revalidate membership and scope on subscription, batch and heartbeat; close revoked stream, clear cache and projection; revoked access never replayed. On connection loss display last-confirmed time and stale/unknown, disable inferred states; fetch authoritative snapshot/reconcile. Cancel/review remain authenticated HTTP actions with explicit confirmation.

![Event integration: transaction, durable event log, authorised stream, client projection, timeline and 3D office.](diagrams/03-07-events.png)

*Figure 7. The same event projection serves 3D and accessible monitoring; controls return through policy-checked API.*

## 9. Phase 5 Virtual AI Agent Office

Lazy module office/{scene,assets,rigs,animation,projection,inspection}; R3F Canvas with orthographic isometric default (azimuth ~45°, elevation ~35.3°), Drei bounded OrbitControls zoom/rotate/reset; low-poly environment with labelled stations. Select actual runtime entity using raycast or keyboard-accessible list; inspection panel shows scoped ticket, task, safe summary, evidence, tool results, errors, review, time/token/cost history; filter/search and emergency stop controls use same API. Scene view cannot mutate workflow. Six proposed stylised human role appearances (stage 1 §5):

| Role | Appearance |
|---|---|
| Supervisor | Navy suit, white shirt and tie. |
| Triage | Light blue business-casual, headset. |
| Knowledge | Purple cardigan and glasses. |
| Diagnostic | Grey hoodie, technical casual clothing. |
| Resolution | Green business-casual clothing. |
| Quality Assurance | Amber/orange clothing, clipboard. |

Shared proportions, geometry, skeletal rig and reusable clips; Blender optional; Meshy AI/Mixamo only after source/licence checks. Asset manifest version, checksum, clip names, licence/provenance and size; glTF/GLB via loader, cached immutable assets. Each active character is bound to an actual instance/run and labelled with its definition and ticket; idle shown only for confirmed available runtime capability. Deterministic functions labelled workflow/tool, not independent characters presenting false agents. Demo fixtures conspicuously labelled separate from operational metrics.

| Backend signal | Presentation mapping |
|---|---|
| Confirmed idle / assigned | Idle pose; walking/sitting to assigned workstation as presentation, not inferred duration. |
| Planning/working, retrieval, diagnostic tool | Analysing/typing, searching, or tool indicator respectively while state confirmed. |
| Delivered message/handoff | Communication/handoff clip only after actual delivery; no fabricated dialogue. |
| Review requested / terminal | Waiting; completed, failed/blocked, escalated or cancelled only corresponding event. |
| Stale / lost connection | Freeze or neutral reduced-motion pose with stale badge/time; no inferred completion. |

Animation interruptible and never awaited by backend; short clip can end while state persists, text always authoritative. Dynamic loading placeholders, asset/WebGL failure → non-3D list; mobile list default if constrained, responsive 1440×900, 1024×768, 390×844. Reduced motion uses static poses and status text, keyboard controls outside canvas. Reuse meshes/materials/rig clips, compressed meshes/textures, small textures, instancing static props, frustum culling, adaptive DPR/shadows, dispose resources on route exit; demand rendering when idle [8,9]. Profile NFR-17 and AC-E14–16/23: p95 frame ≤33.3ms, initial compressed ≤10 MB, p95 ready ≤12s at 10Mbps/50ms cold cache; Chromium 1080p/8GB integrated graphics, up to six labelled fixtures, 20 runs/10 clients. List independent from asset loading; event sync ≤1s, state accuracy ≥99%, recovery ≥99.5%, no false completion.

## 10. Security and deployment

| Threat / requirement | Control and planned verification |
|---|---|
| Impersonation/IDOR/cross-tenant (SEC-01–03) | JWT verification, live membership, scoped composite IDs, RLS, resource checks, two-tenant negative tests including revoked user, files, retrieval, streams. |
| Injection/poisoning/upload (SEC-04, AIR-01–08) | Quarantine, size/type/parse limits, no external fetch; untrusted context, typed model outputs, current citation validation, abstention; adversarial fixtures. |
| Excessive agency/cost (AIR-08–13) | Server allowlist and scope, synthetic reads, atomic cap/timeout, review/stop/fallback; race, duplicate and outage tests. |
| Leakage/secrets (SEC-05–09) | TLS, private storage, encryption at rest/backups verify provider; server-only secrets, least privilege; exact CORS allowlist and rate limit by principal/tenant/IP; safe logs. OWASP API risks [10]. |
| Integrity/retention/recovery (SEC-10–13) | Transactions, audit, deletion including derived vectors, backup access/restore, incident runbook (stop, revoke, preserve safe audit, assess, repair); RPO ≤24h/RTO ≤4h provisional. |

Synthetic-only deployment; before real pilot assess UK GDPR lawful basis, data roles, DPIA, retention/transfers, vendor terms and independent security review. No compliance or certification claimed. Minimal provider context, no real secrets/documents; provider data settings Stage 4.

![Deployment: GitHub CI, Vercel static SPA, Render API/executor, Supabase and provider over TLS.](diagrams/03-08-deployment.png)

*Figure 8. Proposed deployment topology; provider and region availability checked before release.*

Local: Docker Compose/local Supabase, fake providers and fixtures, Vite and API; CI isolated test DB, migration smoke, lint/type/unit/integration/browser tests; test environment separate project/secrets, no real model calls by default. Portfolio: Vercel static deploy, Render paid entry Docker API/executor, Supabase private DB/Auth/storage in compatible nearby region; test proxy/SSE and parser memory. TLS/CORS allow exact origins; VITE_API_BASE_URL and Supabase publishable config only frontend; backend DATABASE_URL (restricted role), AUTH_JWKS/issuer/audience, STORAGE secret, MODEL_API_KEY/model IDs, budget/retention settings from secret store. Do not expose migration owner or provider key to browser. Health checks manual dependency readiness, safe structured logs, queue/latency/errors/cost alerts. Release tagged image and migrations after backup; compatible previous image rollback, forward-fix destructive migrations; restore isolated then verify permissions. Free tier inactivity/quotas mean ≥99% 24h manual availability is a test target, not SLA.

Cost check (22 December 2026; official USD list prices [11–14], planning £0.80/USD, before tax/FX): Terra $1/$5 per million input/output; embedding $0.02/million. At 250 attempted runs × (6k input + 1.5k output) × 1.2 overhead ≈ £3.24 model; ~0.5m embed tokens ≈ £0.01. Render $7 ≈ £5.60 (512 MB, test), Supabase free if ≤500 MB DB/1 GB files and inactivity acceptable; Pro $25 ≈ £20 if needed. Vercel Hobby $0 for eligible personal project, Pro $20 ≈ £16; verify eligibility/egress. Add £1.25 domain, £5 evaluation allowance: £15.10 base; 25% contingency ≈ £18.88. Supabase Pro raises illustrative total to £43.88; adding Vercel Pro or extra worker could exceed £50. Use capped fixtures/optimise before upgrading; no automatic paid scale. £0–£60 one-off optional assets separately planned within cap or documented reserve; exceptional £50–£100 evaluation reserve requires revised scope. No commercial cost forecast.

## 11. Decisions, traceability and open questions

| ADR | Decision / reason |
|---|---|
| ADR-01 | Modular monolith + durable jobs; avoid distributed overhead; extract worker only measured. |
| ADR-02 | FastAPI-only business plane, Supabase Auth/DB/storage; private schema and RLS, no service-role tenant queries. |
| ADR-03 | Exact scoped pgvector search, versioned evidence; hybrid/index only after evaluation. |
| ADR-04 | Explicit bounded single-agent controller; optional LangGraph/specialists on measured benefit. |
| ADR-05 | Durable log, fetch SSE and REST; replay and snapshot independent of renderer. |
| ADR-06 | R3F low-poly office P5, accessible projection independent; role assets not agent count. |

| Stage 2 requirement group (ranges retain IDs) | Component / planned verification |
|---|---|
| BR-01–02, FR-01–03, FR-14-01/03/05, DR-01–07 | Identity/ticketing; AC-/TC-ID role, lifecycle and fallback; AC-E01–03/20–21. |
| BR-03–04, FR-04–05, DR-08–11 | Knowledge, RAG; AC-E04–07; version/delete/ACL tests. |
| BR-06–07, FR-06–08, AIR-01–14, DR-12–16 | Controller/tools/reviews; AC-E08–13/17/18; observed decision, stop and expiry tests. |
| BR-05, FR-09–10, FR-11-04–06, NFR-17 | Conditional specialist, office/projection; AC-E14–16/22–23. |
| BR-08, FR-02-06, FR-11–14, DR-17–18 | Budgets, events/audit, dashboards/notices; cohort counts, replay and AC-E18–19. |
| SEC-01–13, NFR-01–16 | Cross-cutting tests, p95 manual API ≤2s, 24h ≥99%, outage, accessibility, restore. FR-15/DR-19/BR-09 deferred. |

Proposed repository layout (documentation only): docs/01–07; frontend/src/{app,features,shared,office}; backend/app/{api,domain,services,repositories,adapters,workers,policy}; backend/migrations; tests/{unit,integration,e2e,security}; evaluation/{fixtures,labels,runner,reports}; infra/; .github/workflows/. Stage 4 refines AI implementation; no files of application code created.

Open decisions: verify identity refresh/revocation and RLS/bootstrap design, storage signed URL scope, parser isolation on hosting, worker fencing/memory and queue timing, provider access/rates and embedding dimension, SSE host buffering/replay, asset rights/performance, backup restore. Stage 2 condensed grouping retains detailed IDs in long-form history. No substantive conflict found; event delivery FR-11-04–06 deliberately P5 (minimum P3 durable timeline); Phase 6 extends it. If queue delays violate latency targets, tune/constrain workload and report rather than redefine metric. Phase 4 no specialists qualifying is a valid result, not cancellation of Phase 5.

## 12. References

[1] Pai Khun Satt (2026). ITD-DOC-001, Product Discovery v1.2, 22 December. Internal baseline.

[2] Pai Khun Satt (2026). ITD-DOC-002, Requirements Specification v1.2, 22 December. Internal baseline.

[3] LangChain (n.d.). LangGraph overview. https://docs.langchain.com/oss/python/langgraph/overview

[4] pgvector (n.d.). pgvector documentation. https://github.com/pgvector/pgvector

[5] W3C (2024). Web Content Accessibility Guidelines 2.2. https://www.w3.org/TR/WCAG22/

[6] Supabase (2026). Row Level Security; API keys. https://supabase.com/docs/guides/database/postgres/row-level-security and https://supabase.com/docs/guides/getting-started/api-keys

[7] MDN (n.d.). Using server-sent events. https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events

[8] Three.js (n.d.). OrthographicCamera. https://threejs.org/docs/pages/OrthographicCamera.html

[9] React Three Fiber (n.d.). Scaling performance. https://r3f.docs.pmnd.rs/advanced/scaling-performance

[10] OWASP (2023). API1:2023 Broken Object Level Authorization. https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/

[11] OpenAI (n.d.). GPT-6.1 Terra and text-embedding-3-small model prices. https://developers.openai.com/api/docs/models/gpt-6.1-terra and https://developers.openai.com/api/docs/models/text-embedding-3-small

[12] Render (n.d.). Pricing. https://render.com/pricing

[13] Supabase (n.d.). Pricing and fees. https://supabase.com/pricing

[14] Vercel (n.d.). Pricing; Hobby plan. https://vercel.com/pricing and https://vercel.com/docs/plans/hobby

External technical and pricing sources accessed 22 December 2026; rates, quotas, licences and APIs may change.
