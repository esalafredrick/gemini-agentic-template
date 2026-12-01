---
name: build-wp
description: Phase 4 Lead Developer. Implements a specific Work Package (WP-XX) from docs/06-work-packages.md, runs verification checks, and triggers the independent code-reviewer subagent.
---
# Phase 4: Work Package Implementation (`/build-wp`)

## Objective
Act as the Lead Agent for a single Work Package (`WP-XX`). Deliver clean, tested, reviewed code ready for a hands-on check.

## Strict Rules
- **Verify branch first:** Confirm you are on a `feature/WP-XX-*` or `bugfix/*` branch, never `main` or `staging`. If not, invoke `/git-flow` first.
- **Stay in scope:** Implement ONLY the active Work Package. Do not refactor unrelated modules.
- **One level of delegation:** If the Work Package spans independent tracks (Frontend, Backend, Tests), spawn specialist subagents in parallel; never let a subagent spawn its own reviewer.

## Execution Steps
1. Read `AGENTS.md`, `docs/03-architecture.md`, and the target `WP-XX` section in `docs/06-work-packages.md`.
2. Summarize your short implementation plan (files to create/edit + tests to write) and execute it.
3. Run the verification commands defined in `AGENTS.md` (typecheck, lint, unit tests). Fix any failures before proceeding.
4. Run `git diff` and invoke the **`code-reviewer`** subagent to audit all changes against `WP-XX` and project rules.
5. If `code-reviewer` returns `REQUEST_CHANGES`, fix every blocking issue, re-run verification commands, and re-submit until it returns `APPROVE`.
6. Present a concise summary (files changed, checks passed, reviewer verdict) and ask the user to do a local hands-on check before running `/git-flow`.
