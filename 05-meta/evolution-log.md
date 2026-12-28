---
status: CURRENT
category: meta-evolution
ttl_days: 365
last_reviewed: "2026-12-28"
---

# Repo Evolution Log

> Records how `ai-eng-radar` **improves itself** over time — source swaps, folder reorganizations, scoring/script upgrades, and rubric refinements.

---

## 2026-12-28 — v2: From Static Scaffold → Sensor + Self-Improving Brain
- **Problem diagnosed:** GitHub Actions alone was too rigid/dumb to judge *soft obsolescence* ("X isn't formally deprecated, the market just moved to Y"), surfaced noisy creative posts (`Animating worlds`) and irrelevant EU-only job roles, and had no persistent memory across stateless cloud agent runs.
- **Changes made:**
  1. Added `05-meta/` (`relevance-rubric.md`, `source-ledger.md`, `evolution-log.md`, `automation-prompts.md`) to separate **mutable structure** from **protected invariants** and give stateless Antigravity Cloud Automations durable memory.
  2. Removed dumb weekly GitHub Issue spam from `.github/workflows/weekly-brief.yml` — GitHub Actions now acts strictly as a **silent raw-sensor pipeline** updating snapshots and telemetry.
  3. Added per-source telemetry (`feed_stats` in `data/radar_snapshot.json`, `source_stats` in `data/jobs_snapshot.json`) so the autonomous agent has real hit-rate evidence before dropping/replacing noisy sources.
  4. Tightened `scripts/fetch_jobs.py` region filtering (dropped Germany/France-only roles from India/Global-Remote matches) and capped top brief roles at 2 per company.
  5. Updated `AGENTS.md` to explicitly authorize PR-based repo reorganization, source curation, and script evolution.
- **How to evaluate next run:** Check `source_stats` in `data/jobs_snapshot.json` — decide whether to drop `Arbeitnow` and add 3–5 active India AI product companies' public ATS boards. Check if `mlabonne/llm-course` deserves removal.
