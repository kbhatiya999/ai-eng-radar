---
status: CURRENT
category: meta-prompts
ttl_days: 90
last_reviewed: "2026-12-28"
---

# Antigravity Cloud Automations (Single Source of Truth)

> Each automation prompt lives in **one canonical file** inside [`05-meta/automations/`](./automations/) — no duplicates.

| Automation | File | Schedule (`Asia/Kolkata`) | Version | Deployed |
| :--- | :--- | :--- | :---: | :---: |
| **Weekly AI Eng Radar & Coach** | [`05-meta/automations/weekly-radar.md`](./automations/weekly-radar.md) | Every Sunday, 4:00 PM IST (`0 16 * * 0`) | `v1` | `v0` |
| **Monthly Self-Improving Prune** | [`05-meta/automations/monthly-prune.md`](./automations/monthly-prune.md) | 1st of month, 3:00 PM IST (`0 15 1 * *`) | `v1` | `v0` |

## How Self-Updating Automations Work
1. An agent edits `05-meta/automations/<id>.md`, **bumps `version` (+1)**, and **leaves `deployed_version` unchanged**.
2. `scripts/audit_staleness.py` automatically detects `version > deployed_version` as **Automation Drift** and flags it in `data/staleness_report.md`.
3. The agent mirrors the exact update into [`05-meta/todo.md`](./todo.md) with copy-paste instructions.
4. You paste the prompt body (everything below the `---` frontmatter) into **`antigravity.google.com/remote/sidecars`**, save, and update `deployed_version` to match `version`.
