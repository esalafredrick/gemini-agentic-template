---
name: triage
description: Post-Launch Incident & Bug Triage. Pulls bug details from MantisBT (if given a ticket ID), reproduces with a failing test first, routes hotfix vs. rollback safely, and updates MantisBT + Excel tracker.
---
# Post-Launch Incident & Bug Triage (`/triage`)

## Objective
Handle production alerts or MantisBT QA/bug tickets systematically without blind hotfixes.

## Strict Rules
- **NEVER patch `main` directly.**
- **NEVER delete MantisBT issues or notes.**
- **Test before fix:** Always write a failing reproduction test before modifying production code.

## Execution Steps
1. If a MantisBT ticket ID is provided and MantisBT MCP is connected, fetch the full ticket details and notes via MCP. Classify severity (**P0 Outage** vs. **P1/P2 Bug**).
2. **If P0 Outage / Data Risk:** Immediately recommend rolling back via `docs/07-dr-runbook.md` and pause for human confirmation before attempting any code fix.
3. **If P1/P2 Bug:**
   - Start a `bugfix/<issue-id>` branch via `/git-flow`.
   - Write a failing unit or Playwright test reproducing the exact bug.
   - Implement the minimal fix, verify tests pass, and pass `code-reviewer`.
4. Hand off to `/git-flow` to open a PR with the root cause and regression test attached.
5. **Update MantisBT & Tracker:** Post a note on the MantisBT ticket (if connected) with the PR link and root cause (leaving final ticket closure to QA verification), then run `/sync-tracker`.
