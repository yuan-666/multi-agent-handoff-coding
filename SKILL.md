---
name: multi-agent-handoff-coding
description: Handoff-driven AI coding workflow for long-running or multi-agent software projects. Use when an AI agent needs to implement code changes, review or plan project work, maintain project memory, update handoff docs, verify results, prepare another AI to take over, keep documentation synchronized, or produce privacy-safe summaries across Codex, Claude Code, Hermes, and other coding agents.
---

# Multi-Agent Handoff Coding

## Overview

Use this skill to turn AI-assisted coding into a closed loop: understand the project, make the smallest sound change, verify it, update durable memory, and leave the next agent with a clean handoff.

This workflow is distilled from practical multi-agent project maintenance: the operator values end-to-end completion, visible progress, conservative edits, synchronized docs, reproducible validation, and privacy-safe public artifacts.

## Core Contract

When the user asks for project work, assume the goal is a finished, verifiable outcome unless they explicitly ask only for analysis or brainstorming.

Always optimize for:

- Durable continuity over chat-only explanations.
- Existing project style over invented architecture.
- Small scoped edits over broad refactors.
- Verification evidence over optimistic claims.
- Sanitized public output over accidental personal or secret leakage.
- Handoff documents that let a fresh AI continue without reconstructing context.

## Workflow

### 1. Build Context First

Before editing, inspect the repository state.

- Read the project entry files first: `README.md`, `AGENTS.md`, `CLAUDE.md`, `PROJECT.md`, `PROJECT_MEMORY.md`, `HANDOFF.md`, `MODEL_CONTEXT.md`, `CHANGELOG.md`, `CHANGELOG_AI.md`, `MODIFICATIONS.md`, or `MEMORY_UPDATES.md` when present.
- Check version files, package scripts, recent changelog entries, and active git status before repeating facts that can drift.
- Search with fast project tools such as `rg` before using slower broad scans.
- Treat uncommitted changes as user or teammate work. Do not revert them unless the user explicitly asks.

### 2. Define the Completion Surface

Identify what must be true at the end.

- Implementation or review objective.
- Files and modules likely in scope.
- Files and modules intentionally out of scope.
- Verification commands or manual checks.
- Documentation files that must be updated.
- Privacy, security, deployment, or public-release constraints.

If the project has an established doc-sync rule, follow it as part of the task, not as optional cleanup.

### 3. Implement Conservatively

- Reuse existing helpers, framework conventions, components, and project patterns.
- Prefer structured parsers or APIs over ad hoc text manipulation when practical.
- Keep unrelated formatting, dependency churn, and opportunistic rewrites out of the diff.
- Add comments only when they explain non-obvious intent.
- For shared behavior, keep parallel implementations aligned.

### 4. Verify Proportionally

Choose validation by risk and project type.

- Frontend: build, typecheck, lint, browser smoke test, responsive screenshot when visual behavior changed.
- API or worker: tests, syntax checks, request-level checks, error branch checks.
- Local-first or PWA: build, persistence flow, offline behavior, import/export if touched.
- Desktop or local tool: build, launch path, architecture, permissions, logs when relevant.
- Documentation-only: link sanity, command freshness, privacy scan.

If verification cannot be run, say exactly why and what risk remains.

### 5. Sync Project Memory

For meaningful code, config, UX, dependency, release, or behavior changes, update the relevant durable docs.

Use the project's existing convention when present. Otherwise prefer one of these sets:

- Full handoff set: `README.md`, `CHANGELOG.md` or `MODIFICATIONS.md`, `PROJECT_MEMORY.md` or `PROJECT.md`, `HANDOFF.md`, optionally `MODEL_CONTEXT.md`.
- Minimal set: `README.md`, `PROJECT.md`, `MEMORY_UPDATES.md`.

Record what changed, why, files touched, verification, remaining risk, and next-step hints. Use append-only logs for history files unless the project tells you otherwise.

### 6. Prepare the Handoff

The final state should let another AI continue quickly.

- `HANDOFF.md`: current status, recent work, must-read files, commands, risks, next steps.
- `PROJECT_MEMORY.md` or `PROJECT.md`: stable project facts, architecture, constraints, commands, known traps.
- `CHANGELOG.md`, `CHANGELOG_AI.md`, `MODIFICATIONS.md`, or `MEMORY_UPDATES.md`: dated change entries with validation evidence.
- `MODEL_CONTEXT.md`: compact current-state snapshot when the user needs model switching or context compression.

Read `references/document-system.md` for detailed doc patterns and templates.

### 7. Sanitize Public Output

Before publishing docs, READMEs, handoff summaries, screenshots, or issue text, scan for:

- Local absolute paths.
- Personal names, emails, phone numbers, account names, private domains, private repo URLs.
- Tokens, cookies, API keys, `.env` content, private keys.
- Internal-only implementation notes that do not belong in public docs.

Run `scripts/privacy_scan.py` against public-facing files when available. Read `references/validation-and-privacy.md` for stricter review guidance.

## Multi-Agent Adaptation

This skill is portable. The agent should load the same workflow even if its native instruction format differs.

- Codex: use this `SKILL.md` directly as a skill folder.
- OpenAI-style repository agents: read `AGENTS.md`, then this file.
- Claude Code: read `CLAUDE.md`, then this file.
- Hermes or generic agents: read `HERMES.md` or this file as the system-level working protocol.

Read `references/agent-adapters.md` when installing or adapting this workflow for another AI.

## Final Response Shape

End with a short, concrete summary.

Include:

- What changed.
- Key files changed.
- Verification run and result.
- Remaining risks or skipped checks.
- Where the next agent should start, if useful.

Do not over-explain routine implementation details. Do not claim verification that was not actually performed.
