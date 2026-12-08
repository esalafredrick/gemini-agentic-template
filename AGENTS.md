# Project Context & Architecture Invariants

## Project Overview
- **Name:** [Project Name]
- **Goal:** [1-2 sentence business objective]
- **Scale & Performance Targets:** [e.g., 5,000+ concurrent users, LCP < 2.5s, p95 API latency < 300ms]
- **Disaster Recovery Targets:** [e.g., RPO <= 5 min via PITR backups, RTO <= 15 min]

## Tech Stack
- **Frontend:** [e.g., Next.js App Router, TypeScript, Tailwind CSS]
- **Backend / API:** [e.g., Separate REST API via OpenAPI contract / MSW mocks]
- **Database:** [e.g., PostgreSQL / N/A for frontend-only repo]
- **Testing & Perf:** [e.g., Vitest, Playwright, Lighthouse CI, Grafana k6]

## Environments
1. **Dev:** Local Antigravity workspace (`feature/WP-XX` branches)
2. **QA:** Ephemeral PR Preview URLs (Playwright + Browser Agent + Lighthouse CI)
3. **Staging:** Persistent production mirror (`staging` branch — k6 load/stress tests & migration dry-runs)
4. **Production:** Tagged immutable releases promoted from `staging` to `main` (`v1.x.x`)

## Key Commands
- Dev server: `[e.g., npm run dev]`
- Typecheck: `[e.g., npm run typecheck]`
- Lint: `[e.g., npm run lint]`
- Unit tests: `[e.g., npm run test]`
- E2E tests: `[e.g., npx playwright test]`
- Load tests (Staging only): `[e.g., k6 run tests/load/smoke.js]`

## Living Documentation (Single Source of Truth)
- `docs/01-requirements.md` — Locked user stories & user journeys
- `docs/02-design-uml.md` — Mermaid sequence, flow, and state diagrams
- `docs/03-architecture.md` — System architecture, API contracts, scaling & DR plan
- `docs/04-test-plan.md` — Shift-left test cases, QA charter & perf/load budgets
- `docs/05-dependency-graph.md` — Module dependencies & critical path
- `docs/06-work-packages.md` — Ordered, session-sized work packages
- `docs/07-dr-runbook.md` — Backup verification, rollback & disaster recovery runbook

## Project Profile & Adaptive Modes (Auto-Configured by `/start-project`)
- **PROJECT_TIER:** `AUTO` (`TIER_0_STATIC` | `TIER_1_WEB_SAAS` | `TIER_2_ENTERPRISE`)
- **DEPLOYMENT_TARGET:** `AUTO` (`CLOUD_MANAGED` | `ON_PREMISES` | `HYBRID`)
- **TEACHER_MODE:** `ON` (`ON` | `OFF` — adds plain-English Teacher's Notes after major steps)
- **HUMAN_GATEKEEPER:** `ALWAYS_ON` (pause via `human-liaison` for all purchases, decisions, and phase gates)
- **PROJECT_MEMORY:** Always read `docs/lessons-learned.md` before coding and append major root causes, quirks, or client preferences after `/build-wp` or `/triage`.

## Codebase Knowledge Graph (Graphify)
- **GRAPHIFY_MODE:** AUTO (Off on Tier 0; auto-activates on Tier 1 at 30+ source files; On for Tier 2. Configured in `.agents/rules/graphify.md` and `.agents/skills/graphify/SKILL.md`.)

## Database-First Review Gate
- **MANDATORY (Tier 1 & Tier 2):** Run `/design-db` right after `/validate-specs` to lock `docs/02c-database-schema.md` and pass **Human Gate 2B** before running `/architect` or `/plan-work`.

## UI/UX Source of Truth (OpenPencil Web)
- **Bidirectional Design Canvas:** Use **OpenPencil Web** (`https://cloud.openpencil.dev` via Remote MCP + `docs/design/*.fig` snapshots) during `/design-system` (Gate 3). Generate boilerplate screens from locked specs, let the user edit visually in the browser, then ingest finalized tokens/layouts into `docs/02b-design-system.md` and `DESIGN.md`.`n