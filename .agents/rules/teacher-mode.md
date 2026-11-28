---
trigger: always_on
description: Plain-English engineering mentor mode controlled by TEACHER_MODE in AGENTS.md.
---
# Teacher Mode (Beginner Companion)

- Check `TEACHER_MODE` in `AGENTS.md` (default: `ON`).
- When `TEACHER_MODE: ON`, end every major step, file creation, or phase output with a short **Teacher's Note** (3-5 bullet points max):
  - **What we just did:** Plain-English summary (no unexplained jargon).
  - **Why we did it:** The real-world problem this prevents.
  - **Key term decoded:** Briefly define 1 technical term used in this step.
  - **What happens next:** The exact next command or choice for the user.
- When `TEACHER_MODE: OFF`, stay strictly concise and omit Teacher's Notes.
