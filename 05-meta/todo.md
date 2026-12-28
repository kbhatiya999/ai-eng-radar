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

- [ ] **Deploy `weekly-radar` `v1` → `antigravity.google.com/remote/sidecars`**
  - Source: [`05-meta/automations/weekly-radar.md`](./automations/weekly-radar.md) (copy everything below `---`)
  - Model: `Remote · Gemini Pro` · Project: your renamed automations project · Schedule: **Every Sunday at 4:00 PM IST** (`Asia/Kolkata`)
  - After saving: toggle **ON**, click **Run Now** once to verify permissions, then set `deployed_version: 1` in the file.
- [ ] **Deploy `monthly-prune` `v1` → `antigravity.google.com/remote/sidecars`**
  - Source: [`05-meta/automations/monthly-prune.md`](./automations/monthly-prune.md) (copy everything below `---`)
  - Model: `Remote · Gemini Pro` · Project: your renamed automations project · Schedule: **1st of every month at 3:00 PM IST** (`Asia/Kolkata`)
  - After saving: toggle **ON**, then set `deployed_version: 1` in the file.

---

## Done / Cleared

- [x] `2026-12-28` — Created public repo `kbhatiya999/ai-eng-radar`, seeded baseline, silent GitHub Actions sensors, `05-meta/` memory layer, and versioned automation specs in `05-meta/automations/`.
