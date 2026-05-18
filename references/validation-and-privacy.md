# Validation and Privacy Reference

Use this reference when choosing checks or preparing public-facing output.

## Validation Matrix

| Change Type | Minimum Useful Checks |
| --- | --- |
| Frontend UI | Build, typecheck or lint, browser smoke test, responsive screenshot for visual changes. |
| API or worker | Unit tests, syntax check, request-level smoke test, error-path check when behavior changed. |
| Local-first app | Build, create/read/update flow, persistence check, import/export check if touched. |
| Desktop or local tool | Build, actual launch path, architecture check, permission/log review if errors occur. |
| Documentation | Command freshness, link sanity, privacy scan. |
| Release or deploy | Version consistency, changelog, dry run or provider check, rollback note. |

Scale checks with risk. A one-line copy edit does not need the same verification as a shared auth helper.

## Privacy Review

Before publishing, check for:

- Absolute local paths.
- Emails, phone numbers, real names, private account names.
- Private domains or private repository URLs.
- API keys, tokens, cookies, private keys, `.env` values.
- Screenshots that expose accounts, filesystem paths, dashboard IDs, or secrets.
- Internal handoff notes that should not be in public docs.

Use placeholders such as:

```text
<owner>
<repo>
<domain>
<email>
<local-path>
<token>
```

## Scanner

Run:

```bash
python3 scripts/privacy_scan.py README.md SKILL.md AGENTS.md CLAUDE.md HERMES.md references assets/templates
```

For stricter checks:

```bash
python3 scripts/privacy_scan.py --fail-on medium README.md SKILL.md references
```

Treat scanner output as a review queue. It catches common leaks but cannot prove a file is safe.
