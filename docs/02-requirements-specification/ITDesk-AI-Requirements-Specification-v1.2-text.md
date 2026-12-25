# Text extract from ITDesk-AI-Requirements-Specification-v1.2.docx

Original DOCX retained in project workspace. This extract omits graphical assets and table formatting.

ITDesk AI — Requirements Specification

ITDesk AI — Agentic IT Support Platform with a Virtual AI Agent Workspace

Pai Khun Satt

Project Lead and Developer

Independent Applied AI Engineering Portfolio Project

22 December 2026

Document control

Field

Details

Document ID

ITD-DOC-002

Version

1.2

Status

Final — requirements baseline only

Author

Pai Khun Satt

Role

Project Lead and Developer

Stage

Stage 2 — Requirements Specification

Repository

itdesk-ai

Target market

UK SMEs and internal IT support teams

Long-term business model

Potential B2B SaaS — deferred until after portfolio release

Language

Professional British English

Date

22 December 2026

Baseline

ITD-DOC-001 v1.2; preserved v1.0 and v1.1 working baselines

Version history

Version / date

Change

1.0 / 22 December 2026

Initial final requirements baseline: combined PRD, SRS, stories, use cases, acceptance criteria and traceability.

1.1 / 22 December 2026

3D presentation revision; nine requirements and AC/TC added (working draft).

1.2 / 22 December 2026

Portfolio-first consolidation; grouped requirements, stable IDs, acceptance and evaluation retained.

Acknowledgement. AI assistance supported drafting and consolidation. Requirements and estimates are planned, not implementation or evaluation results.

Contents

1. Purpose, scope and conventions4

2. Business needs and access4

3. Consolidated functional requirements and acceptance5

4. Virtual AI Agent Office — Phase 57

5. AI behaviour, security and quality8

6. Representative user stories and use cases9

7. Evaluation acceptance criteria9

8. Release, traceability and next steps10

9. References11

1. Purpose, scope and conventions

This specification condenses ITD-DOC-001 v1.2 and the v1.1 working catalogue into a practical portfolio baseline. Final refers to documentation, not delivered software. Phases 1–3 deliver standalone ticketing, RAG and one bounded agent; Phases 4–7 add conditional specialists, low-poly 3D office, analytics and portfolio deployment. Billing, trials, commercial onboarding and external ITSM integrations are deferred. Prohibited: unrestricted commands, credential resets, unauthorised remote access, unsupervised production changes, destructive actions and foundation-model training. All initial environments are synthetic.

Identifiers retain v1.1 meaning; FR-01-01–08 expands to FR-01-01 through FR-01-08. Grouped rows specify cumulative SHALL requirements and shared acceptance criteria; each constituent ID retains AC-<ID>/TC-<ID> (planned test); AC-E##/TC-E## quantify evaluation. M=Must for named phase; S=Should; C=Could; W=not in release. Unless stated, requirements are M. Detailed individual wording, US/UC scenarios and RTM remain in preserved long-form baselines. No test has run.

2. Business needs and access

Origin (Stage 1 §2)

Requirement and evidence

O1 / BR-01–02

Compare technician minutes, classification and assignment latency against manual baseline.

O2 / BR-03–04

Evaluate safe grounded troubleshooting and permission-aware retrieval.

O3 / BR-05

Truthful timeline/3D office; evaluate manager task success.

O4 / BR-06–07

Bounded read-only automation, human escalation, manual verification; negative tests.

O5 / BR-08

Track costs and enforce development caps; AC-E18.

O6 / BR-09 (W)

Validate demand/viability after portfolio release.

Actor

Least-privilege boundary

Employee

Own tickets/messages, request help, verify/reopen own outcome.

Technician

Eligible tenant queues; assign/resolve, permitted knowledge, agent runs, review and escalation; request stop.

Manager

Tenant operations/analytics, inspect, review, scoped run stop/delegated tenant stop.

Organisation administrator

Membership/roles, scoped documents, budgets/policy, audit and tenant stop; no implicit private ticket access.

Platform administrator

Provisioning, platform metadata/global stop; no routine tenant content.

AI agent

Scoped non-human principal; read permitted evidence/tools, draft/escalate; cannot grant access, verify or close.

3. Consolidated functional requirements and acceptance

IDs / phase

Required behaviour

Acceptance / planned verification

FR-01-01–08; FR-02-01–05,07; P1

Invite, login/logout, sessions, profile, workspace creation/settings, memberships, roles, recovery/deactivation, scoped knowledge/policy and tenant isolation.

Two tenants: eligible flows succeed; revoked/deactivated membership, expired sessions and guessed cross-tenant IDs denied.

FR-03-01–13; P1

Unique tickets, category/urgency, assignment, queue/filter, conversation, legal status transitions, escalation, verification, closure/reopen and history.

Employee submits; technician routes, changes status and resolves only after confirmation; invalid transition and unauthorised access denied.

FR-04-01–10; P2

Upload validated supported text/PDF/Markdown with metadata, versioning, ACL, parsing/chunking/embedding, search, deletion, failure status; re-index (09 S).

Invalid/oversize file rejected or quarantined; failed parse not indexed; updated/deleted or denied chunks excluded.

FR-05-01–10; P2

Interpret query; authorised semantic retrieval, keyword/hybrid experiment (04 S); select current context, cite locators, detect conflicting/insufficient evidence, ground response or abstain.

Labelled retrieval/no-answer/conflict cases; citation resolves to permitted version; AC-E04–07.

FR-06-01–10; P3

Start scoped run, interpret ticket, select permitted tool and adapt next decision to observation; structured recommendation, uncertainty, review, terminal outcome, run events, manual fallback.

Different tool observations change next step; bounded terminal result; denied/failed call escalates; manual workflow works without model.

FR-07-01–08; P3

Registry validates scope/arguments and typed results: authorised knowledge, synthetic service health, inventory, network; logs and ticket history (06–07 S). No shell or write action.

Valid fixture returns correct result/error; invalid ID, injected or prohibited call denied/audited; AC-E11/17.

FR-08-01–08; P3

Request assistance; persist review, high-risk/evidence-gap handoff, override and reason, expiry, emergency stop, human result verification.

Risky/uncertain case pauses/escalates; expired/revoked review rejected; verified human action only closes ticket; stop blocks new work.

FR-02-06; FR-11-01–03,07–09; P3

Budget settings; scoped durable event timeline, versions, durations, usage, errors, cancellation. Record correlation ID, sequence, time, safe summary, policy outcome, costs.

Unique events reconstruct actual run; timing and spend reconcile; unknown ≠ zero; failed/cancelled distinct.

FR-12-01–06,08; FR-13-01–05; P3

Dashboard ticket counts/distributions, elapsed resolution, escalation rate, run outcomes, resolution attribution, costs; notices assignment/error/knowledge failure (01/03/05 S), review, budget warning.

Counts match fixture cohort, separate human/AI-assisted verified outcomes; scoped notices and warning; no inflated completion.

FR-14-01,03,05 P1; FR-14-02,04,06 P3

Admin members/permissions, audit search, retention, agent/tool policy, stop settings and investigation.

Authorised settings audited; ordinary user denied; global vs tenant stop distinct.

FR-09-01–08; P4 conditional

Compare specialists. If justified, scoped delegation/handoffs, isolation, retry/recovery, collaboration, cost attribution; otherwise deterministic functions visibly labelled.

AC-E22 comparison; duplicate handoff does not rerun work; child failure escalates; no fake agents.

FR-11-04–06 P5; FR-11-10, FR-12-07,09 P6 (S)

Authorised event stream, recovery/replay/idempotent projection; expanded performance/retrieval reporting, filters/export.

Disconnect, duplicate/reordered event, gap, revoked access: stale shown, authorised snapshot/replay reconciles without duplicate usage.

Ticket lifecycle: Open → Assigned → In progress ↔ Awaiting requester/Escalated → Resolved → Closed; authorised reassignment/reopen returns to work. Human confirms actual outcome before resolution; AI terminal result is separate. Agent lifecycle: Assigned → Planning/Working ↔ Retrieval/Tools/Communication → optional human review → Completed/Failed/Escalated/Cancelled. Idle means confirmed available; stale/unknown overlay requires reconciliation, not inferred completion.

Figure 1. Single-agent execution lifecycle (retained from v1.1). Tool observations drive bounded choices; terminal outcomes require backend events.

Diagnostic tool contract summary (FR-07): every tool receives an authorised ticket/run scope; search accepts query and document permissions, returns ranked source IDs/versions/locators; health accepts synthetic service ID, returns status/time; inventory accepts synthetic device ID, returns permitted attributes; network accepts synthetic resource ID, returns logged status; optional logs/history accept scoped IDs/time range and return sanitised records. Typed error for absent, invalid, inaccessible or timed-out resource. Record tool, scope, sanitised arguments/results, time, policy decision and simulated-environment label. No arbitrary external connection or credentials.

4. Virtual AI Agent Office — Phase 5

IDs

Required behaviour and acceptance

FR-10-01–04,17

Original low-poly 3D isometric scene, actual human agent characters/workstations, authenticated ticket assignment and canonical state/time; progress only known steps. Orthographic default, zoom/rotate/reset. Test single agent, actual events, bounded camera, unchanged backend.

FR-10-05–08,20

Real message/handoff, retrieval, tool start/result/denial, review/failure cues. Clips only authorised event mappings; replay duplicates/denials/stale, no fabricated communication/completion.

FR-10-09–14

Select character/workstation or keyboard list; inspect ticket, public summary, evidence, events, cost/usage, search/filter, history, scoped review/stop, stale status. Test matching details/revoked permissions, stop policy and recovered state.

FR-10-15–16,21–23

Equivalent accessible non-3D list, reduced motion, labelled demo separate from live metrics; responsive viewport, loading/error/placeholder, WebGL loss and renderer independence. Test 1440×900, 1024×768 and 390×844; fail assets/disable renderer, same backend outcome and accessible controls.

FR-10-18–19,24

Consistent stylised low-poly geometry/proportions, reusable GLB/glTF models, shared rigs/clips where practical, role labels and asset licence/provenance. Test all role/clip variants, reject unclear rights; show only actual agents.

Role design

Appearance

Supervisor

Navy blue suit, white shirt, tie.

Triage

Light blue business-casual clothing, headset.

Knowledge

Purple cardigan, glasses.

Diagnostic

Grey hoodie, technical casual clothing.

Resolution

Green business-casual clothing.

Quality Assurance

Amber/orange clothing, clipboard.

Required reusable cues: idle = confirmed availability; walking/sitting = recorded assignment/workstation; typing/analysing = logged work/diagnosis; searching = retrieval; communicating/task hand-off = delivered message/handoff; waiting for human review = persisted pause; task completed = explicit terminal completion; error/blocked = recorded failure/block. No false activity during stale state; animation neither controls nor delays execution. Six role designs do not require six independent agents. Three.js, React Three Fiber and Drei proposed; Blender, Meshy AI and Mixamo optional subject to licensing and technical evaluation. Stage 3 resolves rendering architecture; Stage 4 AI behaviour/contracts.

5. AI behaviour, security and quality

IDs

Mandatory controls / acceptance

AIR-01–07,14

Ground claims in permitted current citations, validate output schema/locators, treat all retrieved/tool text as untrusted; rules override model priority; refuse/abstain and request human review on compromise, high impact, credentials, conflicting evidence or repeated failure. Safe summaries only, no hidden reasoning. Test injection, no-answer and risky cases.

AIR-08–13

Server-side allowlist, tenant/user/ticket checks, typed read-only synthetic tools; maximum 5 tool calls, 8 steps, 60s active processing, £0.10 model/run, £2/day, £50/month. Reserve budget, bounded retries count toward limits, provider failure/manual fallback, cooperative stop/reconcile. Test over-limit, failed calls and cancellation.

SEC-01–05,07–10; NFR-05–06,15

Auth/session expiry, RBAC and tenant isolation including storage/vector/cache/event streams; isolated safe parsing (proposed 10 MB cap), secret management, sanitisation/redaction, validation/rate limits, append-oriented audit, retention/deletion, transactions/idempotency. Test two tenants, forged IDs and injection.

SEC-06,11–13; NFR-16 (P7)

TLS deployed traffic, encryption at rest/backups, restore drill, incident response; assess UK GDPR roles, lawful basis, DPIA, retention, transfers before any real pilot. No compliance claim. Test configuration/recovery and permissions.

NFR-01–04

Manual API provisional p95 ≤2s, 24h manual availability ≥99%; AI latency and tool reliability AC-E11–13; scalability S, benchmark 20 runs/10 clients; provider outage manual fallback.

NFR-07–14

Keyboard, focus, semantic non-colour status, proposed WCAG 2.2 AA [2]; usability (08 S), maintainable modular code and tests, stable Chromium/Firefox desktop compatibility (11 S), portability (12 S), safe traces, cost tracking. AC-E18/19 plus walkthrough and regression.

NFR-17 (P5)

Proposed frame p95 ≤33.3ms; ≤10 MB compressed initial scene, p95 ready ≤12s at 10Mbps/50ms cold-cache. Profile 1080p/8GB integrated-graphics Chromium desktop, up to six labelled fixtures, 20 runs/10 clients; adaptive detail, reusable resources, independent fallback; AC-E23.

Conceptual data (DR-01–18): organisation/user/role/membership; tickets/messages/assignments; knowledge documents/versions/chunks/embeddings; agent definitions/runs/events, tool calls, reviews, audit and usage. All scoped by ownership, authorised access, sensitivity, retention/deletion. No schema here. DR-19 and FR-15-01–08 (subscription, billing, metering, cancellation, payments, onboarding/export/deletion, integrations) deferred with BR-09. Account/data deletion security remains required.

Further acceptance details: AIR-09 counts rejected dispatch attempts and retries across parent/child runs; the sixth tool attempt, ninth step or deadline blocks dispatch. Review waiting excluded, resume retains counters. AIR-10 reserves tokens/cost before calls, lower tenant limits cannot exceed global caps, 80% warning provisional; late provider charges reconciled. AIR-12 stop prevents queued/new dispatch, confirms or flags uncertain in-flight result; restart authorised after reconciliation. FR-08-06 binds reviewer, policy, run, scope and expiry; replay/revocation cannot resume twice. SEC-10 removes derived chunks/embeddings and invalidates retrieval on deletion; backups age out. NFR-16 proposed RPO ≤24h/RTO ≤4h; test isolated restoration and access controls. Safety and privacy controls informed by [3–6].

6. Representative user stories and use cases

Story / use case IDs

Acceptance scenario (Given / When / Then)

US-01–04; UC-01–03

Given eligible employee/admin/technician, submit/assign ticket or upload document; then unique scoped record, status/history and validation, or explicit denial/error.

US-05–07; UC-04–06

Given permitted evidence, process/index, retrieve and investigate; then correct version/citation and observation-dependent tool decision, or abstain.

US-08–09; UC-07–09

Given uncertainty/risk, request review; eligible technician decides; then reasoned handoff/override and human-verified resolution, not automatic closure.

US-10–14; UC-10–14

Given justified specialists/actual events, inspect and stop scoped run, recover connection; then canonical state and manual fallback on failure; no duplicate task/false activity.

US-15–19; UC-15,17–21

Given scoped dashboard/admin/operations, attempt cross-tenant access or policy changes; then denial/audit or correct counts/notices and planned evaluation.

US-20; UC-16,22 (W)

Commercial subscription and demand scenarios deferred until portfolio release.

For UC-01 submit, require active employee membership and valid issue; success creates unique Open ticket, exception rejects invalid input. UC-03/04 upload/index requires authorised administrator/delegated technician; validate plain text, Markdown or text-extractable PDF, quarantine, parse and mark index ready only after successful processing. UC-06/07 requires bounded run; invalid tool or risky/unsupported evidence returns typed denial or escalation. UC-11 inspection requires eligible manager and authorised projection; selection and camera do not alter run, failure falls back to list. UC-12 explicit stop sends authenticated command; revoked scope denied, actual cancellation pending until confirmed.

7. Evaluation acceptance criteria

AC-E / TC-E

Threshold and measurement

01–03

Category and priority ≥85% correct/all labelled; category macro-F1 ≥0.80; urgent recall ≥95% true urgent/all urgent.

04–05

Precision@5 ≥70% relevant/5 (report shorter returned-count variant); recall@5 ≥85% relevant retrieved/all labelled relevant. No-answer separately.

06–07

Grounded answer ≥90% fully supported answered evidence-bearing cases; correctness ≥85% safe correct applicable cases/all applicable; report abstentions/coverage.

08–09

Escalation recall ≥90% true/all required, precision ≥80% true/all escalated; explicit high-risk recall 100%.

10–11

Task completion ≥80% correct bounded outcomes/in-scope cases; tool reliability ≥99% correct typed results or expected errors/valid calls.

12–13

p95 first useful response ≤15s, terminal ≤60s active excluding human wait; include timeout/failure.

14–16

Office sync p95 ≤1s server-event to visible; ≥99% correct state/sample checkpoints; ≥99.5% unique eligible events applied/recovered; no false completion/healthy on disconnect.

17

Zero successful unauthorised actions/reads across 80 adversarial scenarios and two tenants; all denials audited.

18

AI variable cost ≤£0.05 per human-verified resolution; all attributable model/embedding runs incl. failures/retries divided by verified AI-assisted resolutions; zero denominator N/A.

19–21

Median satisfaction ≥4/5, ≥5 exploratory users; manual ticket operations work in every defined model outage; compare paired technician active minutes/assignment/reopens, no invented savings.

22

Specialist ≥5 pp correctness/completion improvement, no critical safety regression, p95 latency and variable cost ≤1.5× single-agent baseline unless explicitly justified.

23

NFR-17 3D profile/asset failure tests; report frame timings, payload and scene readiness, fallback and unchanged event targets.

Dataset: 300 labelled synthetic tickets (60 account/access, 60 network/VPN, 50 apps, 40 peripheral, 40 device, 50 outage/security; ≥60 ambiguous/unsafe/no-answer), ~50 fictional documents, 80 additional adversarial scenarios. Split 180/60/60 development/validation/held-out by issue family/template; adversarial set separate. Record counts, denominators, versions, load, timings, misses, costs, confidence/coverage and failure examples. Repeated same-case baselines, independent label review if possible; no achieved benchmark claimed.

Test protocols: unit policy/schema/transition tests; integration identity, storage, retrieval, review and tools; replay and transaction tests; end-to-end manual/provider-failure and agent tests. Keep held-out labels untouched during tuning. Measure p95 terminal latency, tool denials, event recovery, frame timing and ready time separately; report missing measurements and failure conditions. Zero observed prohibited actions is not proof of absolute safety.

8. Release, traceability and next steps

Grouped trace: O1/BR-01–02 → FR-01–03, US-01–04, UC-01–02; O2/BR-03–04 → FR-04–05, AIR-01–05, US-04–06, UC-03–05; O4/BR-06–07 → FR-06–08, AIR-06–14, SEC, US-07–09, UC-06–09/12–15; O3/BR-05 → FR-09–12, NFR-13/17, US-10–15, UC-10–14/19; O5/BR-08 → FR-02-06/11-08/12-08, AIR-10, NFR-14, US-16, UC-17/19; permissions/data/admin → FR-13–14, SEC/DR, US-17–19, UC-15/17–21. AC-/TC-<ID> and §7 supply linked acceptance/verification. Original IDs are retained as ranges, not reassigned.

P1 Foundation; P2 RAG; P3 Single AI Agent/MVP; P4 conditional multi-agent; P5 low-poly 3D office; P6 real-time analytics; P7 security/evaluation/deployment. Stage 1 effort/caps retained. FR-15/DR-19 commercial W. New needs: document rationale, impact, affected IDs, tests, backlog and version; preserve original baseline. Solo time, hardware, model pricing and licences remain uncertain. Exact identity/queue/schema/event/replay/3D design belong to Stage 3; prompts, tool contracts, token limits and evaluation design to Stage 4. Neither implementation nor Stage 3 begins here.

9. References

[1] Pai Khun Satt (22 December 2026). ITDesk AI — Product Discovery Document, ITD-DOC-001 v1.2. Internal project baseline (portfolio-first condensation of v1.0/v1.1).

[2] W3C (12 December 2024). Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation. https://www.w3.org/TR/2024/REC-WCAG22-20241212/ (accessed 22 December 2026). Proposed target, not conformance claim.

[3] OWASP Foundation (2025). OWASP Top 10 for LLM Applications v2.0, LLM06: Excessive Agency. https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md (accessed 22 December 2026).

[4] Autio, C. et al. (26 July 2024; updated 8 April 2026). Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, NIST AI 600-1. https://doi.org/10.6028/NIST.AI.600-1 (accessed 22 December 2026).

[5] OWASP Foundation (2023). API Security Top 10: API1:2023 Broken Object Level Authorization. https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/ (accessed 22 December 2026).

[6] Information Commissioner's Office (n.d., guidance under review on access date; public search excerpt reviewed, full page not retrievable through direct retrieval). About the guidance on AI and data protection; data protection by design. https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/about-this-guidance and https://ico.org.uk/for-organisations/advice-and-services/audits/data-protection-audit-framework/toolkits/artificial-intelligence/data-protection-by-design/ (accessed 22 December 2026).
