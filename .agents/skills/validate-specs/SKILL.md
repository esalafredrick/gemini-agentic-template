---
name: validate-specs
description: Phase 1 Requirement Validator. Audits docs/01-requirements.md for gaps, ambiguities, contradictions, and missing edge cases before design or coding begins.
---
# Phase 1: Spec & Requirement Validator

## Objective
Act as a Senior Business Analyst and QA Lead. Audit `docs/01-requirements.md` to ensure the requirements are complete, unambiguous, testable, and ready for Phase 2 (Architecture & Test Design).

## Strict Rules
- **Do NOT write any application code** during this phase.
- **Do NOT silently invent missing business rules.** Always ask the user to decide.
- Keep questions numbered, concise, and grouped by topic so the user can answer quickly.

## Execution Steps
1. Read `docs/01-requirements.md` and `AGENTS.md`. (If `docs/01-requirements.md` is missing or empty, ask the user to paste or add their user stories and journeys there first.)
2. Audit every user story and user journey against these 5 checks:
   - **Completeness:** Are user roles, entry points, success states, and acceptance criteria clearly defined?
   - **Edge Cases & Errors:** What happens on empty states, invalid inputs, network failures, unauthorized access, or concurrent actions?
   - **Contradictions:** Do any two stories or business rules conflict with each other?
   - **Non-Functional Gaps:** Are scale, performance, media, SEO, or security expectations mentioned where relevant?
   - **Testability:** Can every requirement be verified with a clear pass/fail test case?
3. Output a structured **Spec Audit Report**:
   - **Ready / Clear:** Brief bullet list of well-defined areas.
   - **Blocking Questions (Must Answer):** Numbered list of critical ambiguities or missing rules.
   - **Suggested Edge Cases:** Optional improvements the user can accept or skip.
4. Wait for the user's answers. Once answered, update `docs/01-requirements.md` cleanly with the locked decisions and ask: *"Are you ready to lock `docs/01-requirements.md` and move to Phase 2 (`/architect`)?"*
