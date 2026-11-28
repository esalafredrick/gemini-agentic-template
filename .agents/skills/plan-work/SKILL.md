---
name: plan-work
description: Phase 3 Dependency Analyst & Work Package Planner. Generates docs/05-dependency-graph.md and session-sized docs/06-work-packages.md from approved architecture and requirements.
---
# Phase 3: Dependency Analysis & Work Package Planning

## Objective
Act as a Principal Engineering Manager and Technical Lead. Analyze the approved blueprints and break the project into dependency-ordered, session-sized Work Packages ready for Phase 4 development.

## Strict Rules
- **Do NOT write any application code** during this phase.
- **Ask before assuming:** If any dependency, integration boundary, or priority order is unclear, pause and ask the user before finalizing.
- Every Work Package must be small enough to be implemented, tested, and reviewed in **one focused Antigravity session**.

## Execution Steps
1. Read `AGENTS.md`, `docs/01-requirements.md`, `docs/02-design-uml.md`, `docs/03-architecture.md`, and `docs/04-test-plan.md`.
2. Generate **`docs/05-dependency-graph.md`** containing:
   - A **Mermaid flowchart** showing module/feature dependencies.
   - A **Foundation Layer** list (shared types, design tokens, API client, DB schema) that must be built first.
   - The **Critical Path** (longest chain of dependent tasks).
   - **Parallelizable Tracks** (items that can safely run concurrently using `/swarm`).
   - **Risks & Circular Dependencies** (flag any tight coupling and how to break it).
3. Generate **`docs/06-work-packages.md`** with ordered Work Packages (`WP-01`, `WP-02`, ...). Each Work Package must include:
   - **ID & Title** (e.g., `WP-01: Project Scaffold, Design Tokens & Layout Shell`)
   - **Depends On:** (e.g., `None` or `WP-01`)
   - **Specialist Subagents Needed:** (Frontend / Backend & Migration / Test Automation)
   - **Scope & Files to Create/Touch**
   - **Acceptance Criteria** (concrete, testable checklist mapped to `docs/04-test-plan.md`)
   - **Estimated Session Complexity:** (Small / Medium — split any "Large" package into two)
4. Present a concise summary table of the Work Packages and ask: *"Please review `05-dependency-graph.md` and `06-work-packages.md`. Reply with any scope or order adjustments, or approve to start Phase 4 (`/build-wp`)."*
