---
status: CURRENT
category: meta-rubric
ttl_days: 120
last_reviewed: "2026-12-28"
---

# Relevance-Shift, Source Quality & Self-Improvement Rubric

> This file tells the autonomous **Antigravity Cloud Automation (Gemini Pro)** *how to think* — because real obsolescence is rarely an official "DEPRECATED" banner. Usually, nothing kills an old way formally; the market just quietly moves on to something clearly better.

---

## 1. Detecting Real Shifts (Market Obsolescence vs. Formal EOL)

Every practice, tool, protocol, SDK, or fundamental falls into one of four verdicts:

| Verdict | Signal Criteria | Action in This Repo |
| :--- | :--- | :--- |
| **`RISING`** | Appears across **2+ credible sources** (official lab engineering posts, major SDK/protocol specs, Tier-2 practitioners, or rising share of matching JDs). Solves a real production pain point, not a demo. | Track in `04-radar/upstream-diff.md` or a watch note. Do **not** rewrite `01-baseline/` yet unless promoted. |
| **`CANONICAL`** | Reached primary-source maturity (stable official docs/spec/SDK) **or** sustained production adoption confirmed by 2+ Tier-1/Tier-2 sources + real JD demand. | Promote into `01-baseline/` and **explicitly name what older approach it makes less relevant**. |
| **`FADING` (Soft Obsolescence)** | *Not formally deprecated*, **but**: a newer approach delivers better reliability/simplicity/leverage, frontier models absorbed the old workaround, or strong engineers stopped recommending it. | Move to **`02-swaps/stop-doing.md`** with honest framing: *"Not dead, just no longer the smart bet — switch to X because Y."* |
| **`DEPRECATED / ARCHIVED` (Hard EOL)** | Official sunset notice, archived GitHub repo, EOL package, or breaking spec revision invalidating the old pattern. | Remove from active baselines/sources, record in `02-swaps/stop-doing.md` and `05-meta/source-ledger.md`, and add pattern to `04-radar/sources.yaml` `deprecated_patterns`. |

### Anti-Hype Check (Before Changing `01-baseline/`)
Ask all 3 questions:
1. Is this **still true 3 months from now**, or just a launch-week Twitter spike?
2. Does it **actually change how I build or interview**, or is it cosmetic?
3. What specific **old habit, tool, or assumption does it replace**? *(If it doesn't replace or sharpen anything, don't bloat the baseline.)*

---

## 2. Source Quality & Pruning Rules (Self-Curating Radar)

Use the telemetry inside `data/radar_snapshot.json` (`feed_stats`) and `data/jobs_snapshot.json` (`source_stats`) plus your own judgment from reading items.

### Drop or Demote a Source When:
- **Dead/Archived:** GitHub repo is archived or inactive `> 180` days (unless explicitly kept as a rare timeless reference).
- **Broken:** Feed/API errors across 2+ consecutive runs with no replacement URL.
- **Low Signal-to-Noise:** Frequently outputs fluff, marketing announcements, creative demos, or unrelated roles (e.g., 300 EU-only jobs → `0` India/Global-Remote matches) while missing real engineering substance.
- **Redundant:** Another Tier-1 source already covers everything it reports, faster and more accurately.

### Add or Promote a Source When:
- **Direct Primary Signal:** Official engineering blog, changelog, spec repo, or active maintainer repo that ships real technical depth.
- **Repeatedly Cited:** A repo, author, or company job board keeps showing up inside credible posts or matching JDs.
- **Gap Coverage:** A rising paradigm (new protocol, eval harness, orchestration standard, India AI hiring hub) has **zero** current Tier-1/Tier-2 source watching it.

**Every add/drop/demote MUST be recorded in [`05-meta/source-ledger.md`](./source-ledger.md)** with the date and reason so future stateless runs don't re-add bad sources!

---

## 3. Repo Self-Reorganization Rules

You are **explicitly allowed — and expected — to reorganize this repository** when the current scaffold stops fitting reality:

- **Mutable (change freely via PR):**
  - `01-baseline/`, `02-swaps/`, `03-jobs/`, `04-radar/` — rename, split bloated docs, merge overlapping docs, retire dead topics, add new top-level folders if a new paradigm deserves one.
  - `04-radar/sources.yaml` and `03-jobs/sources.yaml` — add, remove, retier, or replace sources.
  - `config/weekly-policy.json` — evolve `skill_keywords`, `excluded_role_patterns`, or scoring weights when real JDs shift (keep `weekly_caps` tight!).
  - `scripts/` — fix broken parsers, tighten noisy filters (like creative blog posts or irrelevant regions), add better telemetry, or delete unused scripts.
  - `README.md` navigation map — update links whenever files move (preserve the author's first-person `Why I Built This` intent unless asked).
  - `05-meta/automations/*.md` — propose tighter instructions when a run reveals friction (bump `version`, leave `deployed_version`, add To-Do).

- **Protected Invariants (do NOT bypass or delete):**
  1. **Use a branch + Pull Request** for every substantive/structural edit so human Git history protects against bad hallucinations (never force-push or delete history).
  2. **Never remove the anti-overwhelm principle** (the weekly brief stays short and actionable — no 50-link dumps).
  3. **Never commit secrets, tokens, or personal credentials** (public repo!).
  4. **Never fabricate URLs, benchmarks, or release notes.** Verify every external claim before writing it.
  5. **Always validate before opening a PR:**
     ```bash
     python3 -m py_compile scripts/*.py
     python3 scripts/audit_staleness.py
     ```
  6. **Log every structural/source/script change in [`05-meta/evolution-log.md`](./evolution-log.md)** with *what changed, why, and how to judge if it helped*.
