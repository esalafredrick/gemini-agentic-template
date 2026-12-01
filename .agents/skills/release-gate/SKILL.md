---
name: release-gate
description: Phase 6 & 7 Release Manager. Verifies Staging k6 load tests, migration/rollback rehearsals, PITR backups, and Legal/Compliance readiness, then pauses for explicit human Go/No-Go before Production release.
---
# Phase 6 & 7: Staging & Production Release Gate (`/release-gate`)

## Objective
Enforce zero-downtime, load-tested, legally compliant, reversible promotions from `staging` to `main` (Production).

## Strict Rules
- **NEVER tag or promote to Production (`main`) without explicit human approval.**

## Pre-Release Technical Checklist
1. Confirm all PRs in `staging` passed `pr-ci.yml` (Gitleaks, Semgrep, tests, Trivy if Docker) and `/qa-verify`.
2. Verify **Staging k6 load/smoke tests** (`tests/load/`) meet the p95 latency and error-rate budgets in `docs/04-test-plan.md`.
3. If database migrations are included, confirm expand-and-contract rules were followed and both migration + rollback dry-runs succeeded on Staging.
4. Confirm a fresh **automated PITR/snapshot backup** exists and `docs/07-dr-runbook.md` is current.

## Pre-Launch Legal, Privacy & Trust Gate (Verify on Initial Launch & Major Feature Releases)
- **Policies & Disclosures:** Privacy Policy, Terms of Service, Refund/Cancellation Policy, Cookie Policy, and real registered business details/contact info are live and linked.
- **Consent & Data Minimization:** Non-essential cookies/trackers blocked until explicit consent (equal Accept/Reject options, Consent Mode v2 where needed), unticked opt-in form consents, minimal data collection, age-consent guard if applicable, and working data-deletion (DSAR) request process.
- **Honesty & Marketing:** Zero dark patterns, zero hidden fees/taxes at checkout, zero fake reviews or unsupported claims, audited third-party SDKs, and working unsubscribe links in all marketing emails.
- **Licensing & Accessibility:** All fonts/images/videos properly licensed; alt text, WCAG AA color contrast, and full keyboard navigation verified.

## Release Execution
1. Generate concise **Release Notes** (features, fixes, migrations, compliance status, rollback steps).
2. **HUMAN GATE:** Present the checklist summary and ask: *"All Staging & Compliance gates passed. Reply `APPROVE RELEASE vX.Y.Z` to tag and promote to Production."*
