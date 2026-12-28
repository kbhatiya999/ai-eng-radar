# AGENTS.md

Instructions for AI coding agents working inside `ai-eng-radar`.

## Purpose
This repository is a **diff-and-deprecate** living playbook for a developer transitioning from AI-assisted prompting to owning software engineer & Applied AI Engineer. It is **not** an append-only link dump.

## Hard Rules
1. **Never append without considering replacement.** Any addition to `01-baseline/` or `02-swaps/` must either update an existing canonical concept or explicitly record what older habit/SDK/API it replaces.
2. **Respect anti-overwhelm caps.** Never exceed the limits in `config/weekly-policy.json` (`weekly_caps`) when generating weekly briefs.
3. **Require primary-source verification.** Do not mark tools/protocols as `CURRENT` based on blog hype or social threads. Prefer Tier-1 docs, specs, release notes, and official GitHub repos listed in `04-radar/sources.yaml`.
4. **Keep frontmatter intact.** Documents in `01-baseline/` and `02-swaps/` must keep valid YAML frontmatter (`status`, `category`, `ttl_days`, `last_reviewed`).
5. **Keep scripts minimal and resilient.** Scripts in `scripts/` use Python 3.12 stdlib + `pyyaml`. Handle individual network/API errors gracefully so one flaky feed or job board never fails the entire workflow.
6. **Never commit secrets or tokens.** Public repository. Use `GITHUB_TOKEN` from the Actions environment only.

## Verification
Run locally before pushing script changes:
```bash
python3 -m py_compile scripts/*.py
python3 scripts/audit_staleness.py
```
