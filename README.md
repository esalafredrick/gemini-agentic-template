# Gemini Agentic SDLC Template (`v1.0.0`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/badge/release-v1.0.0-brightgreen.svg)](https://github.com/esalafredrick/gemini-agentic-template/releases)
[![IDE](https://img.shields.io/badge/Built%20for-Antigravity%20%2F%20Gemini-4f8cff.svg)](#quick-start)
[![Security](https://img.shields.io/badge/CI-Gitleaks%20%7C%20Semgrep%20%7C%20Trivy-065f46.svg)](SECURITY.md)

An **auto-adaptive, human-in-the-loop Software Development Life Cycle (SDLC) template** for **Google Antigravity IDE** and **Gemini**. It automatically scales its rigor to match your project—from a single static HTML page to a full enterprise or client on-premises platform—while keeping a human firmly in control of every decision, purchase, and production release.

![End-to-End Agentic SDLC Workflow](docs/workflow-diagram.png)

---

## Why This Template?

Most AI coding setups either skip engineering discipline ("vibe coding" straight into fragile code) or drown tiny projects in enterprise boilerplate. This template solves both:

| Project Tier | Best For | Auto-Configured Workflow |
| :--- | :--- | :--- |
| **Tier 0 (`TIER_0_STATIC`)** | Landing pages, portfolios, static HTML/CSS/JS sites | Fast track: lightweight specs, Anti-Slop `/design-system`, responsive, SEO, and accessibility QA, clean static deploy. Skips DB migrations, k6, and Kubernetes. |
| **Tier 1 (`TIER_1_WEB_SAAS`)** | Web apps, e-commerce stores, SaaS MVPs | Full 7-phase loop: UML & architecture blueprints, OpenAPI/Bruno API contracts, subscriptions/cost breakdown, Playwright UI + API QA, Staging mirror, Legal/Privacy gate. |
| **Tier 2 (`TIER_2_ENTERPRISE`)** | Complex platforms (e.g., Jira-scale), microservices, client on-premises | Everything in Tier 1 plus `devops-k8s` & `distributed-systems` rules, On-Premises hardware/capacity sizing (CPU/RAM/IOPS/ports/SSL), Terraform/Helm/Trivy, k6 load testing, and DR runbooks. |

---

## Key Features

* **Mandatory Human Gatekeeper (`human-gatekeeper` + `human-liaison`):** The AI stops and presents plain-English **Decision Cards** (Options, Costs, Trade-offs, Recommendation) before any paid subscription, API key, new dependency, DB migration, scope choice, or production release.
* **Built-In Teacher Mode (`TEACHER_MODE: ON` + `/teach`):** Designed so both non-engineers and experienced leads understand every move. Toggle `TEACHER_MODE: ON` in `AGENTS.md` to receive short, jargon-free *Teacher's Notes* (*what we did, why it matters, what's next*) after every major step—or run `/teach` anytime to decode any file, error, or concept.
* **Design-to-Code with Anti-Slop Guardrails (`/design-system`):** Pulls finalized screens and design tokens directly from **Google Stitch MCP** or **Figma MCP**, while enforcing a **19-Point Anti-Slop Ban** against generic AI layouts.
* **On-Premises Hardware Sizing & Procurement Docs (`/architect`):** Automatically generates `docs/03b-infrastructure-and-costs.md` detailing required subscriptions/licenses, data migration plans, and Dev/Staging/Prod server sizing, ports, TLS/SSL certs, and offline install strategies.
* **Local Visual Command Center (`dashboard.py`):** Zero-dependency dark-mode local dashboard (`http://127.0.0.1:4321`) showing live project completion, Work Package Kanban, MantisBT badges, Git commits/PRs, local disk/RAM, and Docker containers—alongside an auto-synced Excel PM tracker (`/sync-tracker`).
* **Hardened 4-Layer Security & QA:** Local PowerShell safety hooks (`guard-shell.ps1`, `quality-gate.ps1`), GitHub Actions (`Gitleaks`, `Semgrep SAST`, Node 24 lint/tests/audit, `Docker + Trivy`), Playwright UI + `APIRequestContext` API testing, and optional MantisBT defect logging.
* **Enterprise Deliverables & Project Memory:** Generate client-ready **Inception Reports**, **SSL/VAPT Checklists**, **UAT Sign-Off Sheets**, and **Go-Live Handover Packs** via `/client-reports`, while `docs/lessons-learned.md` prevents future chats from repeating solved bugs.

---

## Quick Start

### 1. Create a New Project from This Template
Click **Use this template** on GitHub, or clone `v1.0.0` locally and reset Git history:

```bash
git clone --branch v1.0.0 [https://github.com/esalafredrick/gemini-agentic-template.git](https://github.com/esalafredrick/gemini-agentic-template.git) my-new-project
cd my-new-project
rm -rf .git
git init -b main
git add .
git commit -m "chore: bootstrap project from gemini-agentic-template v1.0.0"
git branch staging
```

### 2. Add Client Docs & Open in Antigravity IDE
1. *(Optional)* Drop any client briefs, Word docs, PDFs, or spreadsheets into `docs/raw/`.
2. Open the new project folder in **Antigravity IDE** and reload the window (`Ctrl + Shift + P` → `Developer: Reload Window`).
3. *(Optional)* Start your live visual dashboard in a terminal:

```bash
python .agents/scripts/dashboard.py
```

### 3. Bootstrap with `/start-project`
Open a fresh Agent chat and type:

```text
/start-project
```

The agent will ingest any files in `docs/raw/`, classify your project into **Tier 0 / 1 / 2** and **Cloud / On-Premises**, preview required accounts/costs, configure `AGENTS.md`, and pause at **Human Gate 1** for your approval.

---

## End-to-End SDLC Workflow

| Phase | Slash Command | What Happens | Human Gate |
| :--- | :--- | :--- | :--- |
| **0. Setup** | `/ingest-docs`, `/start-project` | Converts raw docs to Markdown, selects Tier & deployment target, previews costs. | **Gate 1:** Approve Tier, target & budget |
| **1. Specs & Design** | `/validate-specs`, `/design-system` | Finds spec gaps (zero code); pulls Stitch/Figma tokens & applies 19-Point Anti-Slop Ban. | **Gates 2–3:** Lock specs & approve visual design |
| **2. Architecture** | `/architect` | Auto-sized blueprints, UML, OpenAPI/Bruno specs, subscriptions & On-Prem hardware sizing (`03b`). | **Gate 4:** Approve blueprint & provision accounts/keys |
| **3. Planning** | `/plan-work`, `/sync-tracker` | Splits project into ordered Work Packages (WPs); updates Excel & visual dashboard. | **Gate 5:** Approve build order & scope |
| **4. Build & Review** | `/git-flow`, `/build-wp` | Codes 1 WP per fresh chat; read-only `code-reviewer` audits diff; hooks & `pr-ci.yml` verify. | **Gate 6:** Local browser spot-check & PR |
| **5. Automated QA** | `/qa-verify` | Runs Playwright UI + API tests, responsive, SEO, and accessibility & Lighthouse; logs defects to MantisBT. | **Gate 7:** Review QA & merge to `staging` |
| **6–7. Staging & Go-Live** | `/client-reports`, `/release-gate` | Staging migration/load dry-run (`staging.yml`), UAT/SSL packs, backups & 20-point Legal Gate. | **Gate 8:** Final `APPROVE RELEASE` & GitHub deploy gate |
| **8. Post-Launch** | `/change-request`, `/triage` | Formal scope-change impact analysis or incident triage / P0 rollback via `docs/07-dr-runbook.md`. | **Gate 9:** Approve CR or emergency rollback |

> **Need an explanation at any step?** Type `/teach <file, error, or concept>` for a plain-English breakdown tailored to your codebase.

---

## Optional MCP Integrations

Store all MCP API keys **outside Git** in your local user config (e.g., `%USERPROFILE%\.gemini\config\mcp_config.json` on Windows or `~/.gemini/config/mcp_config.json` on macOS/Linux). Never commit secrets into the repository.

### Google Stitch MCP (AI Wireframing & Screen-to-Code)
```json
{
  "mcpServers": {
    "stitch": {
      "serverUrl": "[https://stitch.googleapis.com/mcp](https://stitch.googleapis.com/mcp)",
      "headers": {
        "X-Goog-Api-Key": "YOUR_STITCH_API_KEY"
      }
    }
  }
}
```

### Figma MCP & MantisBT MCP
Connect Figma MCP (for existing Figma design files) or MantisBT MCP (for automated QA defect filing) in the same local `mcp_config.json` file. All skills gracefully skip any MCP server that is not connected.

---

## Repository Structure

```text
.
├── AGENTS.md                        # Project profile (PROJECT_TIER, DEPLOYMENT_TARGET, TEACHER_MODE)
├── .agents/
│   ├── agents/                      # Subagents: code-reviewer (read-only), human-liaison
│   ├── dashboard/index.html         # Local Visual Command Center UI
│   ├── hooks/                       # PowerShell safety & quality gates (guard-shell, quality-gate)
│   ├── rules/                       # 2 always-on rules + 7 on-demand engineering rules
│   ├── scripts/                     # Python tools: convert-docs, sync-tracker, dashboard
│   └── skills/                      # 15 scoped SDLC slash-command skills
├── .github/workflows/               # pr-ci.yml, staging.yml, production.yml
├── docs/
│   ├── adr/                         # Architecture Decision Records
│   ├── change-requests/             # Formal scope-change impact logs
│   ├── raw/ & ingested/             # Raw client specs -> converted Markdown
│   ├── reports/                     # Generated Inception, SSL/VAPT, UAT & Handover packs
│   ├── dashboard-links.json         # Quick links (GitHub, MantisBT, Staging, Grafana)
│   ├── lessons-learned.md           # Persistent project memory for future agent sessions
│   └── tracker-state.json           # Source of truth for Excel tracker & Command Center
├── tests/                           # Playwright API/Bruno collections & k6 load tests
├── SECURITY.md                      # Secret-handling & vulnerability reporting policy
└── LICENSE                          # MIT License
```

---

## Security & License

* **Security:** Read [SECURITY.md](SECURITY.md) before configuring API keys or CI secrets. Built-in `Gitleaks` checks and `.gitignore` rules protect against accidental leaks.
* **License:** Released under the [MIT License](LICENSE) — free to use, fork, and adapt for personal, client, or enterprise projects.
