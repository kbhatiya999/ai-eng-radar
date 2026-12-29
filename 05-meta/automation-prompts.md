---
status: CURRENT
category: meta-prompts
ttl_days: 90
last_reviewed: "2026-12-28"
---

# Antigravity Cloud Automations (Single Source of Truth)

> Each automation prompt lives in **one canonical file** inside [`05-meta/automations/`](./automations/) — no duplicates.  
> Antigravity Web Cloud Automations support **Daily / Weekly** schedules, so **monthly deep pruning** runs automatically inside `weekly-radar` on the **1st Sunday of each month** (day 1–7).

| Automation | File | Schedule (`Asia/Kolkata`) | Version | Deployed |
| :--- | :--- | :--- | :---: | :---: |
| **Daily High-Signal Job & Alert Pulse** | [`05-meta/automations/daily-pulse.md`](./automations/daily-pulse.md) | Every day, 9:00 AM IST (`0 9 * * *`) | `v1` | `v0` |
| **Weekly AI Eng Radar & Coach** *(+ 1st-Sunday Deep Prune)* | [`05-meta/automations/weekly-radar.md`](./automations/weekly-radar.md) | Every Sunday, 4:00 PM IST (`0 16 * * 0`) | `v2` | `v0` |

## How Self-Updating Automations Work
1. An agent edits `05-meta/automations/<id>.md`, **bumps `version` (+1)**, and **leaves `deployed_version` unchanged**.
2. `scripts/audit_staleness.py` automatically detects `version > deployed_version` as **Automation Drift** and flags it in `data/staleness_report.md`.
3. The agent mirrors the exact update into [`05-meta/todo.md`](./todo.md) with copy-paste instructions.
4. Update **`antigravity.google.com/remote/sidecars`** and set `deployed_version` to match `version`.
