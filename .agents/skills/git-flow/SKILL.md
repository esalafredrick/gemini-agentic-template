---
name: git-flow
description: Safe Git & GitHub workflow manager. Handles starting feature/bugfix branches, pulling latest changes, conflict resolution, Conventional Commits, and opening Pull Requests.
---
# Safe Git & GitHub Workflow (`/git-flow`)

## Objective
Manage all Git branching, syncing, committing, and PR creation cleanly without ever risking `main` or `staging`.

## Strict Safety Rules
- **NEVER commit, push, or force-push directly to `main` or `staging`.**
- **NEVER run `git reset --hard`, `git push --force`, or delete unmerged branches** without explicit user confirmation.
- Always check `git status` before switching branches or committing so untracked secrets or `.env` files are never staged.

## Supported Operations

### 1. Start Work (`start <WP-XX | issue-id>`)
1. Fetch latest remote state: `git fetch origin`.
2. Ensure local `main` is up to date (`git checkout main && git pull origin main`).
3. Create and switch to the new branch:
   - Work Package: `git checkout -b feature/WP-XX-short-slug`
   - Bug fix: `git checkout -b bugfix/issue-ID-short-slug`
4. Confirm the active branch name to the user.

### 2. Sync & Conflict Resolution (`sync`)
1. Fetch `origin` and merge/rebase the latest `origin/main` into the current feature branch.
2. If **merge conflicts** occur:
   - List every conflicting file clearly.
   - Explain both sides of the conflict and propose a resolution.
   - **Pause and ask the user to confirm** before finalizing the conflict resolution and committing.

### 3. Commit & Open PR (`pr`)
1. Run `git status` and `git diff --stat` to verify only intended files are modified and no secrets/`.env` files are staged.
2. Stage changes and commit using **Conventional Commits**:
   - Format: `<type>(<scope>): <concise summary>` (e.g., `feat(hero): add Cloudflare Stream video hero [WP-02]`).
3. Push the branch: `git push -u origin <current-branch>`.
4. Open a Pull Request (via GitHub MCP or `gh pr create`) targeting `staging` (or `main` if `staging` is not used yet) with:
   - **Title:** `[WP-XX]` or `[#issue-id]` + concise summary.
   - **Body:** What changed, Acceptance Criteria checked, verification commands run, and any migration/config notes.
