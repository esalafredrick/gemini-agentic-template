---
name: sync-tracker
description: Automated PM Tracker Sync. Updates docs/tracker-state.json with Work Package progress, % completion, dependencies, blockers, QA status, Mantis IDs, and remarks, then regenerates docs/project-tracker.xlsx.
---
# Automated Project Tracker Sync (`/sync-tracker`)

## Objective
Keep `docs/tracker-state.json` and `docs/project-tracker.xlsx` synchronized with actual engineering and QA progress so the human always has an accurate Excel dashboard.

## When to Run
Invoke after `/plan-work`, `/build-wp`, `/qa-verify`, `/change-request`, or `/release-gate`—or anytime the user asks for a progress update.

## Execution Steps
1. Read `docs/06-work-packages.md` and `docs/tracker-state.json`.
2. If MantisBT MCP is connected, check open/resolved QA tickets linked to active Work Packages.
3. Update `docs/tracker-state.json` for every affected Work Package:
   - `status`: `Not Started` | `In Progress` | `In QA` | `Blocked` | `Done`
   - `percent_complete`: integer `0`–`100`
   - `dependencies`: list of prerequisite WP-IDs
   - `blockers`: concise description or `"None"`
   - `qa_status`: `Pending` | `Pass` | `Fail`
   - `mantis_ids`: list of MantisBT issue IDs (e.g., `["#104"]`)
   - `remarks`: key implementation notes, risks, or client change references
   - `updated`: current `YYYY-MM-DD` date
4. Run `python .agents/scripts/sync-tracker.py` to regenerate `docs/project-tracker.xlsx`.
   - If `openpyxl` is missing, tell the user to run `pip install openpyxl` and pause.
5. Output a concise executive status summary: **Overall % Done**, **Completed vs. Remaining WPs**, **Active Blockers**, and **Open Mantis QA Tickets**.
