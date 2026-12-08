---
name: design-system
description: Principal Product Designer & Design Systems Architect. Generates boilerplate UI screens in OpenPencil (docs/design/*.op) via MCP/op CLI from locked specs, ingests user visual edits back from OpenPencil, and locks docs/02b-design-system.md and DESIGN.md at Human Gate 3.
---
# Design System & Bidirectional UI/UX Workflow (`/design-system`)

## Objective
Establish **OpenPencil (`docs/design/*.op`)** as the bidirectional UI/UX source of truth before `/architect` or application code:
1. **Generate Boilerplate (IDE -> OpenPencil):** Read `docs/01-requirements.md`, `docs/ingested/*`, and `docs/02c-database-schema.md` (when present) to generate responsive desktop + mobile boilerplate screens in `docs/design/<project>.op` via OpenPencil MCP or the `op` CLI (`layered workflow: skeleton -> content -> refine`).
2. **Human + In-Tool AI Customization:** Pause so the user can visually edit colors, typography, spacing, and layouts inside OpenPencil (manually or with OpenPencil's built-in Gemini assistant). For live `<video>` heroes or interactive widgets, represent them as clearly labeled poster frames in `.op` to be wired as real components in Phase 4.
3. **Ingest & Lock Design Tokens (OpenPencil -> IDE):** Once the user finishes editing in OpenPencil, read the finalized `.op` file via MCP / `op` CLI and write **`docs/02b-design-system.md`** and **`DESIGN.md`** (color tokens, typography scale, spacing/borders, responsive rules, and screen-by-screen UX map) for **Human Gate 3** approval.

## Strict Guardrails
- **Zero Application Code:** Do NOT scaffold Next.js/React pages or backend code during `/design-system`.
- **Spec Compliance Over Generic Layouts:** Every screen and edge-case state in `.op` must map to `docs/01-requirements.md` and `docs/02c-database-schema.md` (never invent conflicting features).
- **Subsequent Visual Changes (`/change-request`):** When the user updates `.op` screens later, re-read the modified `.op` frames via OpenPencil MCP before updating frontend components.