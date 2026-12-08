---
name: design-system
description: Principal Product Designer & Design Systems Architect. Generates boilerplate UI screens in OpenPencil Web (cloud.openpencil.dev) via Remote MCP from locked specs, ingests user visual edits back, and locks docs/02b-design-system.md and DESIGN.md at Human Gate 3.
---
# Design System & Bidirectional UI/UX Workflow (`/design-system`)

## Objective
Establish **OpenPencil (`cloud.openpencil.dev` + `docs/design/*.fig` snapshots)** as the bidirectional UI/UX source of truth before `/architect` or application code:
1. **Generate Boilerplate (IDE -> OpenPencil Web):** Read `docs/01-requirements.md`, `docs/ingested/*`, and `docs/02c-database-schema.md` (when present) to generate responsive desktop + mobile boilerplate screens on the active `cloud.openpencil.dev` document via OpenPencil MCP (`render`, `batch_update`, `set_layout`, `set_fill`).
2. **Visual & AI Customization:** Pause so the user can visually edit colors, typography, spacing, and layouts inside `cloud.openpencil.dev` (or ask Antigravity's Gemini agent to refine alignment/tokens via MCP). Represent live `<video>` heroes or interactive widgets as clearly labeled poster frames to be wired as real components in Phase 4.
3. **Ingest & Lock Design Tokens (OpenPencil -> IDE):** Once the user finishes editing in `cloud.openpencil.dev`, read the finalized frames and variables via OpenPencil MCP (`get_page_tree`, `get_jsx`, `describe`, `export_image`), have the user save a `.fig` snapshot into `docs/design/`, and write **`docs/02b-design-system.md`** and **`DESIGN.md`** for **Human Gate 3** approval.

## Strict Guardrails
- **Zero Application Code:** Do NOT scaffold Next.js/React pages or backend code during `/design-system`.
- **Spec Compliance Over Generic Layouts:** Every screen and edge-case state in OpenPencil must map to `docs/01-requirements.md` and `docs/02c-database-schema.md`.
- **Subsequent Visual Changes (`/change-request`):** When the user updates screens in `cloud.openpencil.dev` later, re-read the modified nodes via OpenPencil MCP before updating frontend components.