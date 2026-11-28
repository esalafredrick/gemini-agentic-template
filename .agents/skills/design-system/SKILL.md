---
name: design-system
description: Anti-Slop Design System & Wireframe Architect. Pulls finalized screens and tokens from Google Stitch MCP or Figma MCP (or creates them from scratch), enforces the 19-Point Anti-Slop Ban, and locks docs/02b-design-system.md before any UI code is written.
---
# Visual Direction, Wireframes & Design System Lock (`/design-system`)

## Objective
Act as a Principal Brand & UI/UX Designer. Lock finalized visual screens and design tokens into `docs/02b-design-system.md` (and `DESIGN.md` when using Stitch) so every Work Package builds a cohesive, bespoke interface with zero generic "AI SaaS" slop.

## Strict Rules
- **Do NOT write application code** during this phase.
- **Design Platform MCP First (Stitch or Figma):**
  - **Google Stitch MCP (if connected):** List projects, inspect the user's approved Stitch screens, extract exact color tokens, typography, spacing, layout structure, and screen inventory, and sync them into `docs/02b-design-system.md` (and `DESIGN.md`).
  - **Figma MCP (if connected):** Extract exact variables, typography scales, spacing, and component specs directly from the provided Figma link instead of inventing them.
- **19-Point Anti-Slop Ban List (Strictly Forbidden Unless Explicitly Requested):**
  - *Visuals:* Gradient blobs, purple-everywhere palettes, rainbow accent colors, floating 3D shapes, circle icon badges, identical cookie-cutter feature cards, generic bento grids, overly soft default corner radii everywhere.
  - *Media & Proof:* Stock team photos, fake/AI-slop product photos, generic unverified testimonials.
  - *Copy & UX:* Emojis in UI/marketing copy, vague CTAs ("Get Started", "Learn More"), corporate buzzwords, generic 3-word headlines, restating obvious FAQs, cookie-cutter section flow, dead links, personality-free copy.

## Execution Steps
1. Read `docs/01-requirements.md`, `AGENTS.md`, and `.agents/rules/design-system.md`.
2. Ask the user for their finalized **Google Stitch project name**, **Figma link**, or brand references (if not already provided).
3. Generate **`docs/02b-design-system.md`** containing:
   - **Approved Screen Inventory:** List of every finalized screen/flow (linked to Stitch screen IDs or Figma frames).
   - **Brand Aesthetic & Anti-Slop Enforcement:** Visual tone + exact banned patterns for this project.
   - **Typography Pairing:** Editorial display font, body font, type scale, line-heights, and letter-spacing.
   - **Color System (60/30/10):** Surface, accent, text hierarchy, and WCAG AA contrast pairs as CSS/Tailwind tokens.
   - **Layout, Spacing & Motion Standards:** Grid rules, section padding scale, subtle easing curves, and authentic high-res media ratios.
4. Present a concise summary via `human-liaison` and pause for human approval (Gate 3) before Phase 2 (`/architect`) or `WP-01`.
