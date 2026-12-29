---
status: CURRENT
category: meta-todo
ttl_days: 30
last_reviewed: "2026-12-28"
---

# Human To-Do Queue (Things the Agent Cannot Change Alone)

> Antigravity Cloud Automations can edit files, sources, scripts, **and their own source specs in `05-meta/automations/`** via PR — **they cannot edit the live UI schedules/prompts inside `antigravity.google.com`.**
> `scripts/audit_staleness.py` automatically detects whenever `version > deployed_version`.

---

## Pending To-Dos (Max 3 Active)

- [ ] **Deploy `daily-pulse` `v1` → `antigravity.google.com/remote/sidecars`**
  - Source: [`05-meta/automations/daily-pulse.md`](./automations/daily-pulse.md)
  - Schedule: **Daily at 9:00 AM IST** (`Asia/Kolkata`) · Model: `Remote · Gemini Pro`
  - Toggle **ON**, then reply `done` (or set `deployed_version: 1`).

---

## Done / Cleared

- [x] `2026-12-29` — Confirmed `weekly-radar` `v3` running live in Antigravity Web (merged PR #1 after dropping `404` `enterpret` board; refreshed live Ashby/Greenhouse/RSS telemetry).
- [x] `2026-12-28` — Unmade redundant scaffolding: removed `.github/workflows/`, `scripts/build_weekly_brief.py`, `data/weekly_brief.md`, and `05-meta/automation-prompts.md`. One system only (**Antigravity Cloud Automations + 3 Python sensor scripts**).
