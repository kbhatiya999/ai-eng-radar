---
status: CURRENT
category: meta-evolution
ttl_days: 365
last_reviewed: "2026-12-29"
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

## 2026-12-28 — v2.1: Versioned Automation Specs & Automatic Drift Detection
- **Problem diagnosed:** Duplicating prompts inside prose docs makes it ambiguous what is actually deployed in Antigravity Web vs. updated in Git.
- **Changes made:**
  1. Created `05-meta/automations/weekly-radar.md` and `05-meta/automations/monthly-prune.md` as single-source specs with `version` and `deployed_version` frontmatter.
  2. Added automatic drift check (`version > deployed_version`) to `scripts/audit_staleness.py` so pending human UI updates always show up in `data/staleness_report.md` and `README.md` metrics.
  3. Slimmed `05-meta/automation-prompts.md` to an index pointing straight to those files (zero duplication).

## 2026-12-28 — v2.2: Daily + Weekly Cadence (Matching Antigravity UI Constraints)
- **Constraint hit:** Antigravity Web Cloud Automations only support **Daily** and **Weekly** schedules (no monthly schedule option).
- **Changes made:**
  1. Retired `05-meta/automations/monthly-prune.md` and folded its deep prune & restructure pass into `05-meta/automations/weekly-radar.md` (`v2`, triggered automatically on the **1st Sunday** of each month, day 1–7).
  2. Added `05-meta/automations/daily-pulse.md` (`v1`, Daily at 9:00 AM IST) — strictly **low-noise**: only surfaces fresh high-fit jobs (`>= 60`), urgent Tier-1 breaking changes/archivals, or `todo.md`/drift alerts; otherwise prints a 3-line quiet-day note.

## 2026-12-28 — v3.0: Unmake Redundant Scaffolding (Single System)
- **Why:** Running both GitHub Actions crons and Antigravity Cloud Automations duplicated scheduling and risked merge conflicts on `main`. `build_weekly_brief.py` and `automation-prompts.md` were redundant once Gemini Pro + `05-meta/automations/*.md` owned the full loop.
- **Removed:** `.github/workflows/`, `scripts/build_weekly_brief.py`, `data/weekly_brief.md`, `05-meta/automation-prompts.md`.
- **Kept:** 3 focused deterministic sensor scripts (`fetch_radar.py`, `fetch_jobs.py`, `audit_staleness.py`) invoked directly by `weekly-radar.md` (`v3`) and `daily-pulse.md` (`v1`).

## 2026-12-29 — v3.1: Ashby Support, `"Indiana" != "India"` Fix, Engineering Feeds & Soft-Obsolescence Swaps
- **Problems diagnosed:**
  1. `scripts/fetch_jobs.py` used substring matching (`"india" in loc_low`), causing US Public Sector role listing `"Indiana"` to falsely match India.
  2. High-signal India AI hiring (OpenAI, Sarvam, Outmarket, Applied Intuition, Metaforms) lives on **Ashby**, which `fetch_jobs.py` couldn't fetch yet.
  3. `04-radar/sources.yaml` lacked an Anthropic engineering/playbook feed, still tracked stale `mlabonne/llm-course` (326d inactive), and pulled PR fluff from `OpenAI News`.
  4. `scripts/fetch_radar.py` had a dead overwritten `feeds = sorted(...)` call.
- **Changes made:**
  1. Fixed word-boundary location matching (`contains_term`) and added `fetch_ashby` in `scripts/fetch_jobs.py`.
  2. Added 5 verified India Greenhouse boards (`enterpret`, `prodigal`, `karya`, `emergenceai`, `gitlab`) and 5 verified Ashby boards (`openai`, `sarvam`, `outmarket`, `applied`, `metaforms`) to `03-jobs/sources.yaml`.
  3. Replaced `OpenAI News` with `OpenAI Developer Blog`, added `Anthropic Engineering Blog` + `Claude Blog` (via `Olshansk/rss-feeds`), dropped `mlabonne/llm-course`, and added rising watch repo `a2ui-project/a2ui` in `04-radar/sources.yaml`.
  4. Updated `01-baseline/ai-engineer.md`, `01-baseline/modern-dev.md`, and `02-swaps/stop-doing.md` with Dec 2026 primary-source shifts (deterministic harness vs prose `AGENTS.md`, unhobbling over-scaffolded agent harnesses, eval run-to-run variance & trace reading, MCP+A2A under LF AAIF).
  5. Removed dead sort in `scripts/fetch_radar.py`.
- **How to evaluate next run:** Check `source_stats` + `feed_stats` after the next `weekly-radar` sensor run. Drop `Arbeitnow` (and any 0-yield boards after 2 runs), confirm `Ashby:*` parses cleanly with zero errors, verify `Indiana` role no longer matches, and evaluate `Claude Blog` noise ratio.

## 2026-12-29 — v3.2: Decision APIs, Semantic Contracts, Job Board Pruning & Leadership Penalty
- **Problems diagnosed:**
  1. `Arbeitnow` (300), `Greenhouse:Vercel` (81), `Himalayas` (20), and `Remotive` (10) yielded `0` India/Global-Remote matches across consecutive runs (411 wasted raw postings/run).
  2. `scripts/fetch_jobs.py` scored `Manager, Applied AI Architects (India)` (71) and `Staff Software Engineer, AI Engineering` (67) as `Apply Now` — contradicting `03-jobs/criteria.md`.
  3. Both OpenAI (`POST /v1/decisions` GA) and Google (`gemini-decision-2` in A2UI) shipped **typed Decision APIs / decision models**, a durable shift absent from `01-baseline/ai-engineer.md` and `02-swaps/stop-doing.md`.
  4. High-signal production architecture (`concept-first semantic contracts + AST-validated SQL + Remote MCP`) and coding-agent discipline (`goal+check, scoped self-checks, bot independence`) landed in Dec 21–22 primary sources.
- **Changes made:**
  1. Dropped `Arbeitnow`, `Himalayas`, `Remotive`, `Greenhouse:Vercel` and added verified HTTP 200 Ashby boards `Lyric` (`lyric`, Bengaluru Applied AI) and `Certa` (`certa`, India AI Engineer) in `03-jobs/sources.yaml`.
  2. Updated `scripts/fetch_jobs.py` seniority penalty to `-25` and added `"manager"`/`"mgr"`.
  3. Updated `01-baseline/ai-engineer.md`, `01-baseline/modern-dev.md`, and `02-swaps/stop-doing.md` with Decision APIs, semantic SQL contracts, MCP `2026-07-28` precision details (OAuth 2.1, Streamable HTTP, Mar 30 2027 next spec, validate tool args in handlers), and scoped agent checks / independent thinking.
  4. Logged all source verdicts, `WebMCP` rising watch, and the `Google Developers Blog` missing-`pubDate` quirk in `05-meta/source-ledger.md`.
- **How to evaluate next run:** Confirm `Lyric` + `Certa` appear in `source_stats` with active India matches, check whether `Staff`/`Manager` titles stay in `Stretch`, watch `Razorpay`/`Sarvam`/`Applied Intuition`, and track `WebMCP` & `a2ui` adoption.
