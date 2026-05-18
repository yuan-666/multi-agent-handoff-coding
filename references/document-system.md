# Document System Reference

Use this reference when a project has no clear AI handoff structure, or when deciding which docs must be updated after a change.

## Preferred Full Set

Use this set for larger or long-running projects.

| File | Purpose |
| --- | --- |
| `README.md` | Public or human-facing setup, usage, deployment, and project overview. |
| `CHANGELOG.md` or `CHANGELOG_AI.md` | Dated user-facing or AI-facing change history. |
| `MODIFICATIONS.md` | Dated implementation log, useful when the repo uses that name. |
| `PROJECT_MEMORY.md` or `PROJECT.md` | Stable facts: architecture, commands, constraints, conventions, known traps. |
| `HANDOFF.md` | Short first-read file for the next AI or human maintainer. |
| `MODEL_CONTEXT.md` | Optional compact context file for model switching or context compression. |

## Minimal Set

Use this set for small projects that do not need several docs yet.

```text
README.md
PROJECT.md
MEMORY_UPDATES.md
HANDOFF.md
```

If the project is tiny, `HANDOFF.md` can point to `PROJECT.md` and the latest `MEMORY_UPDATES.md` entry.

## Update Rules

Update durable docs when a task changes:

- Product behavior.
- Public UI or API behavior.
- Build, test, deploy, or release commands.
- Dependencies, environment requirements, or config.
- Data schema, storage rules, or migration assumptions.
- Known risks, limitations, or next-step guidance.
- Version or release state.

Do not update durable docs for trivial formatting, exploratory commands, or failed experiments unless the failure teaches a future maintainer something important.

## Handoff Entry Shape

```md
# HANDOFF

## Current State
- ...

## Recently Completed
- ...

## Must Read
- `PROJECT.md`
- `MEMORY_UPDATES.md`

## Commands
- `npm run build`
- `npm run lint`

## Risks
- ...

## Next Start
- ...
```

## Change Log Entry Shape

```md
## YYYY-MM-DD - Short title

Reason:
- ...

Changes:
- ...

Files:
- ...

Validation:
- `command` passed

Risk:
- ...

Next:
- ...
```

Prefer append-only history. Rewrite older entries only when correcting stale or unsafe public information.
