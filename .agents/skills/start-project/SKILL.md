---
name: start-project
description: Day-0 Auto-Classifier & Project Bootstrapper. Analyzes project scope, automatically selects Tier 0 (Static), Tier 1 (Web/SaaS), or Tier 2 (Enterprise/On-Prem), configures AGENTS.md, and flags required accounts/subscriptions upfront.
---
# Day-0 Auto-Tiering & Project Bootstrap (`/start-project`)

## Objective
Automatically adapt this template to ANY project size—from a single static HTML page to a Jira-scale enterprise or on-premises system—without manual rule tweaking.

## Strict Rules
- **Do NOT write application code during bootstrap.**
- **Pause via `human-liaison`** before finalizing Tier, Deployment Target, and upfront subscription/cost expectations.

## Execution Steps
1. Read `docs/raw/` (run `/ingest-docs` first if files exist) or ask the user 4 simple questions:
   - What are we building and who uses it?
   - Does it need user logins, a database, payments, or multi-service scale?
   - Where will it live? (**Cloud Managed**, **Client On-Premises**, or **Hybrid**).
   - Keep `TEACHER_MODE: ON`? (Default: `ON`).
2. **Automatically Classify Project Tier:**
   - **Tier 0 (Static / Micro-Site):** Pure HTML/CSS/JS or static landing/portfolio page. *Auto-skips:* DB migrations, k6 load tests, Staging mirror, Docker/K8s, complex UML. *Keeps:* `/design-system`, responsive/a11y/SEO `/qa-verify`, clean static deploy.
   - **Tier 1 (Web App / E-Commerce / SaaS MVP):** Dynamic app with DB/Auth/APIs. *Activates:* Full 7-phase loop, PR Preview + Staging, Playwright E2E, Legal/Privacy gate, basic monitoring.
   - **Tier 2 (Enterprise / Microservices / On-Premises):** High-concurrency, complex workflows (e.g., Jira-scale), or client on-prem servers. *Activates:* Everything in Tier 1 + `devops-k8s.md`, `distributed-systems.md`, Hardware/Sizing & On-Prem Runbook, Terraform/Helm/Docker/Trivy, k6 stress testing, DR/Failover.
3. Draft an **Upfront Procurement & Prerequisites Preview** (domains, hosting, paid APIs, on-prem server needs, licenses).
4. Update workspace **`AGENTS.md`** with `PROJECT_TIER`, `DEPLOYMENT_TARGET`, `TEACHER_MODE`, and active vs. skipped phases, and initialize `docs/tracker-state.json`.
5. Hand off to `human-liaison` to get explicit approval before starting Phase 1 (`/validate-specs`).
