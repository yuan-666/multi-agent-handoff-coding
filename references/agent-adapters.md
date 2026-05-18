# Agent Adapter Reference

Use this reference when installing the workflow into different AI coding tools.

## Codex

Codex can load the repository as a skill because it contains `SKILL.md` with required frontmatter.

Recommended install:

```bash
mkdir -p ~/.codex/skills
git clone https://github.com/yuan-666/multi-agent-handoff-coding.git ~/.codex/skills/multi-agent-handoff-coding
```

Trigger phrase:

```text
Use the multi-agent-handoff-coding skill for this repo change.
```

## OpenAI-Style Repository Agents

Keep `AGENTS.md` at the repository root or paste its contents into the agent's project instructions. The file points the agent back to `SKILL.md` for the detailed workflow.

## Claude Code

Use `CLAUDE.md` as the project instruction file or add it to Claude Code memory. Keep `SKILL.md` available for the deeper workflow.

## Hermes and Generic Agents

Paste `HERMES.md` or `SKILL.md` into the system or project instruction layer. If the agent has a file search tool, tell it to read this repository before beginning project work.

## Portable Prompt

```text
Use the multi-agent-handoff-coding workflow. Read current project docs and code, make the smallest safe change, validate it, update project memory and handoff docs, scan public output for private information, and summarize changes, checks, and risk.
```
