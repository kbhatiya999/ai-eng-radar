# AGENTS.md

Instructions for AI coding agents and **Antigravity Cloud Automations** working inside `ai-eng-radar`.

## Purpose
This repository is a **self-improving, diff-and-deprecate** living playbook for a developer upgrading out of older/AI-vibe-coding habits into owning modern software engineering and transitioning into an Applied AI Engineer role.

## Architecture: Dumb Sensors + Smart Self-Improving Brain
- **GitHub Actions (`.github/workflows/`)** = silent, free raw-sensor collector (`fetch_radar.py`, `fetch_jobs.py`, `audit_staleness.py`).
- **Antigravity Cloud Automations (`05-meta/automation-prompts.md`)** = reasoning, soft-obsolescence judgment, source curation, and repo reorganization.

## You Are Explicitly Authorized to Self-Improve
You are **not** locked to the initial folder layout or source lists. Read [`05-meta/relevance-rubric.md`](./05-meta/relevance-rubric.md) first. You may freely propose via Pull Request:
- Dropping dead, broken, noisy, or low-yield sources and adding stronger primary sources (always record decisions in `05-meta/source-ledger.md`).
- Splitting, merging, renaming, retiring, or creating docs/folders when the current scaffold stops fitting reality (update `README.md` map and log in `05-meta/evolution-log.md`).
- Improving scripts, scoring weights, filters, and `config/weekly-policy.json` skill vocabulary when telemetry shows false positives/negatives.
- Putting copy-paste-ready tasks in `05-meta/todo.md` whenever an improvement requires the human to act outside Git (e.g., updating Antigravity Cloud Automation UI prompts/schedules, secrets, or plugins).
- Updating the automations themselves: edit the single source of truth in `05-meta/automations/<id>.md`, bump `version` by `+1`, leave `deployed_version` unchanged, and mirror the update in `05-meta/todo.md`. (`audit_staleness.py` flags the drift automatically.)

## Protected Invariants (Do Not Break)
1. **Replace or refine — don't hoard.** Flag soft obsolescence (*"not officially dead, just fading"*) as well as hard EOL.
2. **PRs, not destructive force-pushes.** Human Git history protects against bad edits.
3. **Keep weekly briefs strictly capped** per `config/weekly-policy.json`.
4. **Verify primary sources.** No invented URLs, benchmarks, or hype-driven rewrites.
5. **Preserve the author's first-person intent** in `README.md` (`Why I Built This`).
6. **Never commit secrets or tokens** (public repository).

## Verification (Required Before Opening a PR)
```bash
python3 -m py_compile scripts/*.py
python3 scripts/audit_staleness.py
```
