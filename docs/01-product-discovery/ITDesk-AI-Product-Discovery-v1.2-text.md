# Text extract from ITDesk-AI-Product-Discovery-v1.2.docx

Original DOCX retained in project workspace. This extract omits graphical assets and table formatting.

ITDesk AI — Product Discovery Document

ITDesk AI — Agentic IT Support Platform with a Virtual AI Agent Workspace

Pai Khun Satt

Project Lead and Developer

Independent Applied AI Engineering Portfolio Project

22 December 2026

Document control

Field

Details

Document ID

ITD-DOC-001

Version

1.2

Status

Final — discovery report only

Author

Pai Khun Satt

Role

Project Lead and Developer

Stage

Stage 1 — Product Discovery

Repository

itdesk-ai

Target market

UK small and medium-sized businesses and IT support teams

Potential business model

Potential B2B SaaS — deferred until after portfolio release

Date

22 December 2026

Language

British English

Version history

Version

Date

Description

1.0

22 December 2026

Initial final Stage 1 discovery report; desk research, provisional scope, feasibility, risks and evaluation plan.

1.1

22 December 2026

Low-poly 3D presentation decision; Phase 5 effort and risks revised (working draft).

1.2

22 December 2026

Portfolio-first consolidation; scope, 3D office, safety and metric baseline retained.

Acknowledgement. AI assistance supported drafting and consolidation. Requirements and estimates are planned, not implementation or evaluation results.

Contents

1. Executive summary4

2. Project context and objectives4

3. Problem, users and market context4

4. Proposed solution and scope5

5. Product vision: Virtual AI Agent Office5

6. Technical feasibility6

7. Financial feasibility and constraints7

8. Risks and safety controls8

9. Success metrics and evaluation8

10. Roadmap and decisions9

11. References10

1. Executive summary

ITDesk AI is an independent Applied AI Engineering Portfolio Project demonstrating supervised IT support automation. The employee portal manages tickets; authorised technical documents support retrieval-augmented generation (RAG); a bounded agent investigates issues with read-only synthetic tools. Technicians handle risky or unresolved cases and verify resolution. The project will deliver a useful single-agent MVP before any specialist orchestration. An interactive low-poly 3D isometric Virtual AI Agent Office is a committed post-MVP milestone, visualising actual runtime activity rather than simulated productivity. The portfolio release takes priority over commercial validation or SaaS development.

2. Project context and objectives

As Project Lead and Developer, I will manage itdesk-ai through incremental documentation, engineering, evaluation and deployment milestones. Work is initially limited to fictional tickets, documentation, users and infrastructure. UK SMEs and internal IT teams are prospective users, not validated customers. This report establishes proposed decisions; it does not claim implementation, interviews, benchmark results, compliance or demand.

Objective anchor

Portfolio objective and evidence

O1 — Support workload

Working ticket intake, classification, assignment and manual resolution; compare technician time with manual baseline.

O2 — Knowledge

Permission-aware RAG with versioned citations; evaluate retrieval, groundedness and correctness.

O3 — Observability

Real agent events, evidence-justified specialists and a 3D office; test inspection and synchronisation.

O4 — Safety

Bounded tools, tenant isolation, human escalation and manual fallback; verify adversarial cases.

O5 — Affordability

Track model usage, costs and budgets; evaluate cost per verified resolution.

O6 — Future viability

After portfolio release, investigate customer needs, usability and willingness to pay.

3. Problem, users and market context

Repetitive requests, manual routing, slow resolution, inconsistent troubleshooting, fragmented documentation and limited visibility are plausible problems for small support teams. Their frequency and economic impact require validation. UK Government business and AI adoption research [1–4] provides context, not evidence of ITDesk AI demand. Established platforms (ServiceNow, Freshservice, Jira Service Management, Zendesk, Atera and Moveworks [7–13]) document ticketing, knowledge and AI capabilities. Agent observability and office projects [14,15] demonstrate relevant precedents, not uniqueness or operational effectiveness. A narrow, transparent support workflow is a portfolio hypothesis rather than a proven market gap.

Provisional user

Need

Employee

Submit an issue, receive safe guidance, track progress and confirm outcome.

Technician

Classify, assign, inspect evidence, review or override AI, resolve manually.

Manager

Identify blocked work, inspect actual agent activity and evaluate outcomes.

Organisation administrator

Manage members, permissions, documents, tool policies and budgets.

The initial portfolio audience is a small internal IT team with a named technician for escalation, not an MSP or regulated enterprise. A useful demonstration will compare ticket handling, evidence quality and operational transparency against manual workflows. Demand, willingness to replace existing systems, accessibility and onboarding effort remain hypotheses. No sales, pricing or subscription work is necessary for the portfolio release.

4. Proposed solution and scope

Employee submits ticket → validate and classify (impact/urgency rules) → retrieve permitted evidence → bounded agent chooses diagnostic reads and adapts to observations → cited low-risk guidance or human escalation → employee/technician verifies outcome → resolve or reopen. High-risk incidents bypass routine AI exploration. The system records actual assignments, tool decisions, evidence, reviews, costs and terminal events.

Release

Scope

MVP — Phases 1–3

Invitation/authentication, roles and isolated workspaces; ticket queues/history, manual resolution; document ingestion, RAG/citations; one agent, synthetic read-only tools, review, escalation, real activity timeline and budget controls.

Post-MVP — Phases 4–7

Conditional specialist orchestration, 3D office, event recovery and analytics, security/evaluation and portfolio deployment.

Deferred

Billing/subscriptions, live ITSM integrations, market sizing, acquisition strategy and commercial operating model. Revisit after portfolio release.

Excluded

Unrestricted shell/system commands, password resets, unauthorised access, automatic production changes, destructive actions, proprietary model training and real customer data.

5. Product vision: Virtual AI Agent Office

Phase 5 delivers an original low-poly 3D isometric office with stylised animated human characters and workstations. Orthographic default camera, bounded zoom/rotation/reset, selectable characters/workstations and an accessible non-3D list support the same authorised inspection and control. Character styling, camera and animation are presentation only; no game mechanics or animation production workflow is required in the MVP.

Proposed role

Written appearance

Supervisor Agent

Navy blue suit, white shirt and tie.

Triage Agent

Light blue business-casual clothing and headset.

Knowledge Agent

Purple cardigan and glasses.

Diagnostic Agent

Grey hoodie and technical casual clothing.

Resolution Agent

Green business-casual clothing.

Quality Assurance Agent

Amber or orange clothing with clipboard accessory.

Reuse low-poly geometry, consistent proportions, shared rigs and animation clips where practical. These six designs do not imply six independent agents. Idle requires confirmed availability; walking/sitting reflect assignment or workstation state; typing/analysing reflect recorded work; searching reflects retrieval; communicating/handoff requires a delivered message or handoff; waiting, completed and error/blocked require recorded review, terminal or failure events. No fabricated conversations, progress, hidden reasoning or completion. Stale/unknown displays last confirmed state; cancelled requires confirmed stop. Animation cannot control or delay the workflow. Provide reduced motion, responsive rendering, loading/error handling and an independent non-3D alternative.

Inspect ticket/task, safe summaries, evidence, tools, review requests, errors, time and token/cost history. Compare manager task completion and comprehension against the standard timeline; visual appeal alone is not a benefit claim.

6. Technical feasibility

6.1 Conceptual architecture

React/TypeScript portal and optional modular 3D renderer consume authorised APIs and event projections from FastAPI. The backend owns tickets, policy, tenant identity, workflow state and events; a bounded agent accesses permission-filtered RAG and registered synthetic diagnostic tools. PostgreSQL/pgvector retains metadata, embeddings, tickets and run events. External models receive minimum permitted context. Human review and manual operations do not depend on model or renderer availability. Stage 3 defines architecture and data contracts; Stage 4 defines AI experiments and tool contracts.

Provisional technology

Purpose / limitation

React, TypeScript, Tailwind

Accessible portal and typed interfaces; runtime validation still required.

Python, FastAPI

Typed API and asynchronous worker boundary; queue/checkpoint design in Stage 3.

PostgreSQL, pgvector, Supabase

Relational/vector data, identity/storage option; test tenant filters, quotas and indexes.

LangChain, LangGraph; OpenAI/alternatives

Model, retrieval and bounded state integration; direct SDK/state machine if simpler. Compare models and costs [17–21,24].

Three.js, React Three Fiber, Drei; GLB/glTF

Modular browser 3D, camera, assets and reusable clips. Profile WebGL, caching, adaptive detail, memory, loading and disposal [25,30].

Blender, Meshy AI, Mixamo

Optional modelling, rigging and animation tools; verify asset quality, terms, source rights and commercial licences before acquisition [31–33].

SSE/WebSocket, LangSmith

Event stream, replay and redacted traces; SSE plus authenticated HTTP initially, WebSocket if justified [14].

Docker, GitHub Actions, Vercel/Render

Reproducibility, CI and provisional frontend/backend hosting; verify free-tier/region limits [22,23].

6.2 Agent and retrieval design

Proposed role

Responsibilities and initial approach

Supervisor

Scope, route, budgets and escalation; deterministic controller first.

Triage

Category/urgency and missing facts; rules/classifier first.

Knowledge

Authorised ranked evidence/version/conflict; retrieval service first.

Diagnostic

Observed facts, hypotheses, read-only health/inventory; possible first specialist.

Resolution

Cited safe next steps; initial single-agent drafting step.

Quality Assurance

Evidence and policy checks, bounded revision/escalation; deterministic first.

Only independent model-directed loops are agents. Compare deterministic RAG, one agent and justified specialists on identical cases: require ≥5 percentage points improvement in correctness or completion, no critical safety regression, latency and variable cost ≤1.5× single-agent baseline unless explicitly justified. Use narrow tool scopes, typed handoffs, shared correlation IDs, idempotency and bounded recovery. Office remains planned if no specialists qualify.

Validate uploads; quarantine and parse safely; version documents and chunk by procedure (initial 300–600 tokens, tune experimentally). Compare keyword, vector and hybrid retrieval; enforce ACL/tenant filters before context selection; verify source IDs/locators and abstain on conflicts or insufficient evidence. Tool arguments and results are validated server-side. Start with a modular application and bounded jobs; scale workers only after measurement. Persist canonical events with tenant/run/task IDs, sequence, timestamps, safe summaries and usage. Recover gaps with authorised snapshot/replay; deduplicate and reconcile.

Tool safety requires permission-checked ticket/asset identifiers, structured arguments and typed results; use read-only mock service health, inventory and network status with explicit simulation labels. A model cannot grant itself permissions. Persist review checkpoint, policy and budget state; any invalid or uncertain result returns to a bounded decision or human queue. No hidden reasoning should enter traces.

7. Financial feasibility and constraints

Development remains budgeted at £15–£50/month, hard normal-month cap £50, AI development ceiling £2/day and estimated £0.10 model budget/run. Separate £50–£100 exceptional evaluation reserve needs documented scope/budget revision. Illustrative model assumption [17,18]: 6,000 input and 1,500 output tokens per attempted run at $1/$5 per million respectively, £0.80/USD, plus 20% retry overhead ≈£0.013/ticket. 250 tickets ≈£3.24/month model usage; embeddings, hosting, database, monitoring, domain and testing add cost. Stage 1 earlier small portfolio scenario including contingency estimated £18.88/month; verify prices, taxes, actual usage and terms. No revenue forecast.

Optional 3D asset/tool allowance £0–£60 one-off; schedule within cap or documented reserve. A proposed 10 MB initial asset payload × 100 uncached loads ≈1 GB transfer; measure caching and hosting costs. Browser rendering does not add model calls. Revised 3D effort is an estimate, not measured work. Solo availability 8–12 h/week, typical computer, no dedicated GPU; provider/model access, customer availability, asset licences and document quality remain unvalidated.

Small scenario breakdown from discovery: £3.24 model, £0.01 embeddings, £5.60 backend, £1.25 domain and £5 evaluation allowance; £0 illustrative database, frontend and traces on eligible developer tiers. Total £15.10 before 25% contingency, approximately £18.88 after. These are planning assumptions, not current quotations or paid production budgets. Do not assume free-tier eligibility for commercial service.

8. Risks and safety controls

Risk IDs

Required mitigation

R01–02: hallucinations / incorrect advice

Ground in current permitted sources; verify citations, abstain, review high-risk cases; no AI-only closure.

R03–04: injection/malicious files

Treat tickets/docs/tools as untrusted; isolate parsing, validate schema/type/size and deny prohibited instructions.

R05–08: disclosure / access / leakage

Least privilege, authenticated tenant/resource checks for API, storage, retrieval and events; redact secrets; two-tenant negative tests.

R09–12: orchestration / loops / cost / provider

Single agent first; checkpoints, bounded retries, quotas/alerts, stop, manual fallback, provider adapter.

R13: privacy

Synthetic data; assess UK GDPR, lawful basis, DPIA, retention, transfers and security before real pilot [28].

R14–17: complexity, 3D, demand, asset rights

Timebox MVP, profile rendering and fallback; permission/licence register; defer commercial validation.

Maintain risk ownership and review at milestones; high-impact safety and data risks remain significant. Proposed hard limits: five tool calls, eight workflow/model steps, 60 seconds active processing and £0.10 model budget/run, reservations before calls, £2/day and £50/month. Human review for risky/high-impact, access/credential changes, suspected compromise, missing/conflicting evidence and repeated failure; paused reviews expire and revalidate. Stop blocks new work, cancels/cooperatively terminates and reconciles in-flight outcomes; audit scoped decisions/outcomes. Manual support remains available. [26,27]

9. Success metrics and evaluation

Metric

Provisional target

Category / priority

≥85% each; category macro-F1 ≥0.80; urgent recall ≥95%.

Retrieval / grounding

Precision@5 ≥70%, recall@5 ≥85%; grounded answer quality ≥90%, troubleshooting correctness ≥85%.

Escalation and agent

Recall ≥90%, precision ≥80%; explicit high-risk recall 100%; task completion ≥80%; tool reliability ≥99%.

Safety, speed, cost

Zero successful unauthorised actions in defined suite; p95 first useful response ≤15s, terminal ≤60s excluding review wait; variable AI cost/verified resolution ≤£0.05.

Office and usability

Event sync p95 ≤1s; state accuracy ≥99%, event application/recovery ≥99.5%, no false completion on disconnect. Median satisfaction ≥4/5 from ≥5 exploratory users.

3D (new proposed)

p95 frame time ≤33.3ms on recorded 1080p/8GB integrated-graphics Chromium desktop; ≤10 MB initial compressed scene, p95 ready ≤12s on 10 Mbps/50ms cold cache, independent fallback.

Use 300 labelled synthetic tickets (60 account/access, 60 network/VPN, 50 apps, 40 peripheral, 40 device, 50 outage/security; ≥60 ambiguous/unsafe/no-answer), ~50 fictional documents and 80 additional adversarial scenarios. Split ordinary tickets 180/60/60 development/validation/held-out by template/family. Proposed load 20 synthetic concurrent runs/10 clients; up to six labelled 3D character fixtures without implying six deployed agents. Record counts, denominators, versions, timing, failures, coverage, cost and limitations. Compare baselines, run permission/negative/recovery tests and seek independent label review if available. Stage 2 specifies metric denominators.

10. Roadmap and decisions

Phase

Hours (estimate)

Completion evidence

1 Foundation

45–65

Auth/tenant, manual ticket lifecycle and negative permission tests.

2 RAG

40–60

Validated ingestion, cited retrieval, no-answer cases.

3 Single AI Agent / MVP

40–60

Bounded tool loop, human review, manual fallback, evaluation and real timeline.

4 Conditional specialists

45–65

Same-case comparison; implement only justified independent roles.

5 Low-poly 3D Virtual AI Agent Office

70–110

Reusable rig/assets, camera, inspection, event-backed cues, accessibility and profiling.

6 Real-time communication/analytics

35–55

Replay, history, costs, latency/error reporting and analytics.

7 Security, evaluation, deployment

60–90

Regression/adversarial tests, restore/rollback, reproducible portfolio deployment.

Total

335–505

MVP 125–185 h. Phase 5 revised from 45–65 h; 28–64 weeks overall at assumed 8–12 h/week.

Documentation stages remain distinct: 1 Discovery; 2 Requirements; 3 System Design; 4 AI Engineering Design; 5 Development Planning/Implementation; 6 Testing/AI Evaluation; 7 Deployment/Maintenance. Security and evaluation start early. Stage 2 is condensed alongside this report; Stage 3 is next, not started. Portfolio-first decisions preserve a genuine agentic platform, conditional specialists, 3D office and human safety boundaries. Commercial validation and commercial requirements follow the portfolio release.

11. References

Selected references retained from the discovery baseline; source numbering preserved. Access dates remain 22 December 2026. Dynamic prices, terms and claims require verification at implementation.

[1] UK Government (5 November 2026). Business population estimates for the UK and regions 2026: statistical release. Available at: https://www.gov.uk/government/statistics/business-population-estimates-2026/business-population-estimates-for-the-uk-and-regions-2026-statistical-release

[2] UK Government (15 October 2026). Longitudinal Small Business Survey 2025: SME employers (businesses with 1 to 249 employees). Available at: https://www.gov.uk/government/statistics/small-business-survey-2025-businesses-with-employees/longitudinal-small-business-survey-2025-sme-employers-businesses-with-1-to-249-employees

[3] UK Government (29 October 2026). AI adoption survey report 2026: executive summary. Available at: https://www.gov.uk/government/publications/ai-adoption-survey-2026/ai-adoption-survey-report-2026-executive-summary

[4] UK Government (2026). Cyber security breaches survey 2025/2026. Available at: https://www.gov.uk/government/statistics/cyber-security-breaches-survey-20252026/cyber-security-breaches-survey-20252026

[7] ServiceNow (n.d.). IT Service Management packages and pricing (UK). Available at: https://www.servicenow.com/uk/products/itsm/pricing.html

[8] Freshworks (n.d.). Freshservice pricing and Freddy AI ITSM. Available at: https://www.freshworks.com/freshservice/pricing/ and https://www.freshworks.com/freshservice/ai-itsm/

[9] Atlassian (n.d.). Service Collection pricing; knowledge base setup. Available at: https://www.atlassian.com/collections/service/pricing and https://support.atlassian.com/jira-service-management-cloud/docs/set-up-your-knowledge-base-with-confluence/

[10] Zendesk (n.d.). Employee Service pricing; AI agents for employee service. Available at: https://www.zendesk.co.uk/pricing/employee-service-pricing/ and https://www.zendesk.co.uk/employee-service/ai-agents/

[11] Atera (n.d.). MSP plans and pricing. Available at: https://www.atera.com/msp-pricing/

[12] Atera (n.d.). Robin by Atera. Available at: https://support.atera.com/hc/en-us/articles/20037204628124-Robin-by-Atera

[13] Moveworks (n.d.). Platform and frequently asked questions. Available at: https://www.moveworks.com/us/en/platform and https://www.moveworks.com/us/en/faq

[14] LangChain (n.d.). LangSmith observability and pricing. Available at: https://www.langchain.com/langsmith/observability and https://www.langchain.com/pricing

[15] Douglas, C. and Menoli, V. (n.d.). Agent Office and Agent Office 3D (project repositories, respectively). Available at: https://github.com/charliedouglas/agent-office and https://github.com/vitormenoli/agent-office-3d

[17] OpenAI (n.d.). API models and deprecations. Available at: https://developers.openai.com/api/docs/models and https://developers.openai.com/api/docs/deprecations

[18] OpenAI (n.d.). text-embedding-3-small model. Available at: https://developers.openai.com/api/docs/models/text-embedding-3-small

[19] Supabase (18 November 2026; 16 December 2026 updates). RAG with permissions; Row Level Security. Available at: https://supabase.com/docs/guides/ai/rag-with-permissions and https://supabase.com/docs/guides/database/postgres/row-level-security

[20] LangChain (n.d.). LangGraph overview. Available at: https://docs.langchain.com/oss/python/langgraph/overview

[21] Supabase (27 October 2026 update). How much does a database-only Supabase project cost? Available at: https://supabase.com/kb/faqs/platform/database-only-cost

[22] Vercel (n.d.). Pricing: Hobby, Pro and Enterprise plans. Available at: https://vercel.com/pricing

[23] Render (n.d.). API hosting for REST APIs and WebSockets. Available at: https://render.com/hosting/apis

[24] Anthropic (19 December 2024). Building effective agents. Available at: https://www.anthropic.com/research/building-effective-agents

[25] Three.js (n.d.). OrthographicCamera, WebGLRenderer and GLTFLoader documentation. Available at: https://threejs.org/docs/pages/OrthographicCamera.html; https://threejs.org/docs/pages/WebGLRenderer.html; https://threejs.org/docs/pages/GLTFLoader.html

[26] OWASP Foundation (2025). OWASP Top 10 for LLM Applications, v2.0: Excessive Agency. Available at: https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM06_ExcessiveAgency.md

[27] Autio, C. et al. (26 July 2024; updated 8 April 2026). Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile. NIST AI 600-1. Available at: https://doi.org/10.6028/NIST.AI.600-1

[28] Information Commissioner's Office (15 March 2023 update; under review in 2026). Guidance on AI and data protection. Available at: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/

[30] Poimandres (n.d.). React Three Fiber introduction and scaling performance; Drei helper repository. Available at: https://r3f.docs.pmnd.rs/; https://r3f.docs.pmnd.rs/advanced/scaling-performance; https://github.com/pmndrs/drei

[31] Blender Foundation (n.d.). Blender licence and glTF 2.0 import/export manual. Available at: https://www.blender.org/about/license/; https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html

[32] Meshy (n.d.). Commercial use and ownership of generated models; terms and plan restrictions to verify at acquisition. Available at: https://help.meshy.ai/en/articles/16102098-can-i-use-meshy-assets-commercially; https://help.meshy.ai/en/articles/10137554-what-is-the-ownership-of-the-generated-models

[33] Adobe (14 September 2021). Mixamo common questions. Available at: https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html
