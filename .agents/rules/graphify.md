---
trigger: always_on
description: Consult the graphify knowledge graph at graphify-out/ for codebase and architecture questions.
---

## graphify

This project has a graphify knowledge graph at graphify-out/.

Rules:
- For codebase or architecture questions, when `graphify-out/graph.json` exists, first run `graphify query "<question>"` (CLI) or `query_graph` (MCP). Use `graphify path "<A>" "<B>"` / `shortest_path` for relationships and `graphify explain "<concept>"` / `get_node` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` / `get_section` returns that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than `GRAPH_REPORT.md` or raw grep output.
- If graphify-out/wiki/index.md exists, navigate it instead of reading raw files
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context
- After modifying code files in this session, run `graphify update .` to keep the graph current (AST-only, no API cost)

## Auto-Adaptive Tier Policy (Template Rule)
Check `PROJECT_TIER` and `GRAPHIFY_MODE` in `AGENTS.md`:
- **TIER_0_STATIC:** Stay OFF unless the user explicitly runs `/graphify`.
- **TIER_1_WEB_SAAS (`AUTO`):** Auto-activate once the repo reaches 30+ source files (excluding `node_modules`, `dist`, `.git`, `docs`).
- **TIER_2_ENTERPRISE (`AUTO`):** Auto-activate at the start of Phase 4 (`WP-01`).
- **Missing CLI Fallback:** If `graphify` is not installed on the user's machine yet, pause via `human-liaison` with install instructions (`uv tool install graphifyy` or `python -m pip install graphifyy`) instead of failing.
- **Updates:** Run `graphify update .` (or `graphify hook install`) after code edits to refresh the local AST graph with zero API cost.
