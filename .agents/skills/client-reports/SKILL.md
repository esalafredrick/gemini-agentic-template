---
name: client-reports
description: Enterprise Deliverable & Compliance Pack Generator. Compiles formal Inception Reports, SSL/TLS & VAPT Remediation Checklists, UAT Sign-Off Sheets, and Go-Live Handover Packs from existing project docs into docs/reports/.
---
# Client Deliverables & Compliance Reports (`/client-reports`)

## Objective
Generate formal, client-ready consulting and enterprise reports on demand without duplicating work—sourcing facts directly from `docs/01` through `docs/07` and `docs/tracker-state.json`.

## Supported Reports (Ask user which one to generate if not specified)
1. **Inception Report (`docs/reports/inception-report.md`):** Executive summary, locked scope, assumptions, milestones, risks, roles, and communication/change-request governance (run after Phase 1-3).
2. **SSL/TLS & VAPT Audit Pack (`docs/reports/security-vapt-report.md`):** TLS 1.2/1.3 & certificate renewal verification, security headers, Semgrep/Gitleaks/Trivy scan evidence, and a VAPT Findings & Remediation tracker table (Severity, Finding, Fix PR, Retest Status).
3. **UAT Sign-Off Sheet (`docs/reports/uat-signoff.md`):** Plain-English business test scenarios from `docs/04-test-plan.md`, Staging URL, Pass/Fail columns, MantisBT defect links, and formal client approval signature block.
4. **Go-Live & As-Built Handover Pack (`docs/reports/handover-pack.md`):** Final architecture, On-Prem/Cloud hardware specs (`03b`), admin/user ops guide, backup/DR runbook (`07`), SSL/domain renewal schedule, and credential handover checklist (never embed raw secrets).

## Execution Steps
1. Read relevant `docs/*.md` files, `docs/tracker-state.json`, and `docs/lessons-learned.md`.
2. Draft the requested report inside `docs/reports/` (note: if the client needs `.docx` or `.pdf`, remind the user it can be exported via Pandoc).
3. Pause via `human-liaison` for human review before sending externally.
