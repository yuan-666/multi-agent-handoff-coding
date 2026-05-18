# Claude Code Instructions

Use this repository as a portable skill for AI-assisted software work.

Primary instruction:

Read `SKILL.md` and follow it as the project operating protocol.

Working rules:

- Start by reading existing project docs and the files relevant to the user's request.
- Avoid speculative rewrites. Match the codebase's current style.
- Preserve unrelated local changes.
- Implement, verify, and document the result.
- Keep `README.md`, project memory, changelog or modification logs, and handoff docs synchronized when the task changes project behavior or state.
- Use `scripts/privacy_scan.py` before publishing public-facing documentation.

Final response:

Summarize what changed, list validation performed, call out skipped checks or risk, and give the next agent a short starting point when useful.
