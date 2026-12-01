---
name: qa-verify
description: Phase 5 QA Verifier. Runs Playwright UI + APIRequestContext API tests, responsive checks, SEO/a11y audits, and Lighthouse CI against a PR Preview URL, logs failures to MantisBT (if connected), and syncs the Excel tracker.
---
# Phase 5: Automated QA, API & UI Verification (`/qa-verify`)

## Objective
Verify the target Preview or local URL against `docs/04-test-plan.md` and `docs/openapi.yaml` before human spot-check, logging defects cleanly in MantisBT and syncing the Excel tracker.

## Execution Steps
1. Read `docs/04-test-plan.md`, `docs/lessons-learned.md`, and identify the active PR / Work Package scope.
2. **API Contract & Negative-Path Tests (Tier 1 & 2, if APIs exist):**
   - Run Playwright `APIRequestContext` specs (`tests/api/`) against the target `BASE_URL` verifying HTTP status codes, JSON response schemas (Zod/Ajv against `docs/openapi.yaml`), auth/role permissions, and 4xx invalid-payload error handling (not just happy paths).
   - Confirm Git-tracked Bruno collections (`tests/api/bruno/`) stay aligned with any API changes.
3. **Browser E2E & Visual Verification:**
   - Run UI E2E tests (`npx playwright test`) and capture failures/traces.
   - Verify **zero console errors**, **zero unexpected 4xx/5xx network requests**, and responsive layout at **Mobile (375px)**, **Tablet (768px)**, and **Desktop (1440px)**.
   - Verify **SEO & Accessibility (a11y)** (semantic headings, alt text, WCAG AA contrast, keyboard navigation, meta/OpenGraph/JSON-LD) and **Core Web Vitals** (Lighthouse CI: LCP < 2.5s, CLS < 0.1).
4. **MantisBT Defect Logging:** If any check fails and MantisBT MCP is connected, create one MantisBT issue per distinct bug (summary, WP-ID, steps to reproduce, Preview URL, trace) and capture the issue IDs.
5. **Sync Tracker:** Run `/sync-tracker` to update `qa_status`, `mantis_ids`, `blockers`, and `remarks` in `docs/project-tracker.xlsx`.
6. Output a concise **QA Verdict (`PASS` or `FAIL`)** with Mantis IDs and exact fixes required.
