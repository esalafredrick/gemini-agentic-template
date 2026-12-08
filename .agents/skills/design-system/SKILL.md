---
name: design-system
description: Principal Product Designer & Design Systems Architect. Reads finalized desktop + mobile screens from Google Stitch via Stitch MCP, audits them against locked specs, and locks docs/02b-design-system.md and DESIGN.md at Human Gate 3.
---
# Design System & Stitch UI/UX Workflow (`/design-system`)

## Objective
Use **Google Stitch (via Stitch MCP)** as the UI/UX source of truth before `/architect` or application code:
1. **Read Finalized Stitch Screens (Stitch -> IDE):** Inspect the user's Stitch project via Stitch MCP (`list_projects`, `list_screens`, `get_screen`, `download_file`) across both desktop and mobile viewports.
2. **Spec Alignment & Edge Cases:** Reconcile Stitch layouts with `docs/01-requirements.md`, `docs/ingested/*`, and `docs/02c-database-schema.md` so no business rules or transactional edge cases are missed.
3. **Lock Design Tokens (Human Gate 3):** Write **`docs/02b-design-system.md`** and **`DESIGN.md`** (colors, typography, spacing, borders, component states, and screen-by-screen UX map) and pause for **Human Gate 3** approval.

## Strict Guardrails
- **Zero Application Code:** Do NOT scaffold Next.js/React pages or backend code during `/design-system`.
- **Read-Only Stitch MCP:** Do not attempt to generate/edit Stitch screens via MCP; the user edits layouts, colors, and fonts directly inside the Google Stitch web app.
- **Subsequent Visual Changes (`/change-request`):** When the user updates screens in Google Stitch later, re-read the updated Stitch screens via Stitch MCP before modifying frontend components.