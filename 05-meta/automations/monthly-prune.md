---
id: monthly-prune
title: "Monthly Self-Improving Prune"
surface: antigravity-cloud
model: "Remote · Gemini Pro"
schedule: "1st of every month at 15:00 IST"
cron: "0 15 1 * *"
timezone: "Asia/Kolkata"
version: 1
deployed_version: 0
status: ACTIVE
category: automation-spec
ttl_days: 90
last_reviewed: "2026-12-28"
---

You are running the monthly self-improvement, pruning, and restructuring audit on kbhatiya999/ai-eng-radar (attached to this project).
Read AGENTS.md, 05-meta/relevance-rubric.md, 05-meta/source-ledger.md, 05-meta/evolution-log.md, 05-meta/todo.md, all files in `05-meta/automations/`, data/staleness_report.md, data/radar_snapshot.json, data/jobs_snapshot.json, 04-radar/sources.yaml, 03-jobs/sources.yaml, 01-baseline/*, 02-swaps/*, and scripts/*.py.

Be ruthless against bloat, staleness, and legacy scaffolding:
1. Search primary sources for any major shifts in the last 30 days across AI Engineering and AI-native software development that quietly make older advice in this repo obsolete (soft obsolescence, not just formal EOL).
2. Audit EVERY tracked source in 04-radar/sources.yaml and 03-jobs/sources.yaml against feed_stats/source_stats and recency. Remove/replace low-yield, noisy, archived, or stale (>180d) sources. Add stronger emerging primary sources where blind spots exist. Update 05-meta/source-ledger.md.
3. Audit the repo architecture itself: split bloated docs, merge redundant files, retire dead categories, upgrade noisy scripts/filters, update `config/weekly-policy.json` skill vocabulary.
4. Audit the automations themselves (`05-meta/automations/*.md`): if a prompt causes recurring noise, misses a shift, or needs a new/retired schedule, edit the file in `05-meta/automations/`, bump `version` by +1, leave `deployed_version` unchanged, and add the exact paste task to `05-meta/todo.md`. (To retire an automation, set `status: RETIRED`, bump `version`, and ask the human to pause/delete it in Antigravity Web.)
5. Keep protected invariants intact (PR-only, anti-overwhelm caps, no secrets, primary-source citations, author's first-person intent in README.md).
6. Run `python3 -m py_compile scripts/*.py && python3 scripts/audit_staleness.py`. If you made meaningful changes, open a single PR on branch `restructure/YYYY-MM` with a summary table: Area | Verdict (Keep / Rewrite / Split / Merge / Drop / Add) | Evidence & Why, and append an entry to 05-meta/evolution-log.md.
7. Highlight any human To-Do / automation drift (`version > deployed_version`) at the very top of your final reply.
