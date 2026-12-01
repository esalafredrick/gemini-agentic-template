---
name: change-request
description: Mid-Project Change Request Manager. Logs client change requests, performs cross-blueprint impact analysis, pauses for explicit human approval, updates specs/ADRs/Work Packages/Excel tracker, and queues safe execution.
---
# Mid-Project Client Change Request Workflow (`/change-request`)

## Objective
Safely absorb mid-project client scope changes without breaking architecture, silently drifting from specs, or corrupting completed Work Packages.

## Strict Rules
- **NEVER write application code during `/change-request`.**
- **NEVER modify `docs/01-requirements.md`, `docs/03-architecture.md`, or `docs/06-work-packages.md` until the human approves the Impact Analysis.**

## Execution Steps
1. **Ingest & Classify:** If the client provided a file in `docs/raw/`, run `/ingest-docs` first. Assign the next sequential ID (`CR-01`, `CR-02`, ...) and classify the blast radius:
   - *Copy/UI Tweak*
   - *Feature/API Change*
   - *Schema/Architecture Shift*
2. **Impact Analysis:** Read `docs/01-requirements.md`, `docs/02b-design-system.md`, `docs/03-architecture.md`, `docs/04-test-plan.md`, and `docs/06-work-packages.md`. Draft `docs/change-requests/CR-XX-<slug>.md` detailing:
   - Affected docs, routes, components, and tests.
   - Any completed Work Packages that must be reopened or modified.
   - Any database migration (must follow `.agents/rules/database-migrations.md`).
   - Proposed new or updated Work Packages and dependency shifts.
3. **HUMAN GATE:** Present the Impact Analysis summary and pause: *"Reply `APPROVE CR-XX` to update the project blueprints and tracker, or tell me what to adjust."*
4. **Update Blueprints First (Only After Approval):**
   - Mark `CR-XX` as `Approved`.
   - Update `docs/01-requirements.md` (and `02b`, `03`, `04` if impacted).
   - If the change alters an architectural decision, add a new record in `docs/adr/`.
   - Append or update the affected Work Packages in `docs/06-work-packages.md`.
   - Run `/sync-tracker` to reflect the new/updated WPs and remarks in `docs/project-tracker.xlsx`.
5. **Hand Off:** Tell the user the exact next `/git-flow start WP-XX` and `/build-wp WP-XX` command to execute the approved change.
