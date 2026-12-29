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
- [ ] **Deploy `weekly-radar` `v2` → `antigravity.google.com/remote/sidecars`**
  - Source: [`05-meta/automations/weekly-radar.md`](./automations/weekly-radar.md) *(now includes 1st-Sunday Deep Prune!)*
  - Schedule: **Weekly — Every Sunday at 4:00 PM IST** (`Asia/Kolkata`) · Model: `Remote · Gemini Pro`
  - Toggle **ON**, click **Run Now** once to verify permissions, then reply `done` (or set `deployed_version: 2`).

---

## Done / Cleared

- [x] `2026-12-28` — Replaced `monthly-prune` with **Daily (`daily-pulse v1`) + Weekly (`weekly-radar v2` with 1st-Sunday deep prune)** to match Antigravity Cloud Automation schedule options.
