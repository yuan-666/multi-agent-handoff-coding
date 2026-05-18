# Agent Instructions

Read `SKILL.md` before doing project work. Follow the handoff-driven coding workflow unless the user explicitly asks for a different process.

Default behavior:

- Treat coding requests as implementation requests, not just advice.
- Inspect project docs, git status, package scripts, and relevant code before editing.
- Do not revert unrelated user or teammate changes.
- Keep edits tightly scoped to the task.
- Run appropriate validation and report skipped checks honestly.
- Update the project's durable docs when behavior, configuration, UX, dependencies, or release state changes.
- Before publishing docs or summaries, scan for local paths, personal identifiers, secrets, and private URLs.

When no project memory system exists, prefer the minimal set:

- `PROJECT.md`
- `MEMORY_UPDATES.md`
- `HANDOFF.md`

When a project already has names such as `PROJECT_MEMORY.md`, `CHANGELOG_AI.md`, `MODIFICATIONS.md`, `MODEL_CONTEXT.md`, or `HANDOFF.md`, preserve that convention.
