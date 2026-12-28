# ai-eng-radar

> A **diff-and-deprecate** living playbook and weekly automation for transitioning from AI-assisted coding to **owning modern software development** and **Applied AI Engineering** — built to *prune stale habits*, not hoard links.

## Why This Exists *(Written as a Human Proxy)*

When you're trying to level up in your current software developer role *and* prepare for an **Applied AI Engineer** transition at the same time, the internet hands you the worst possible system: endless daily feeds, stale tutorials, and hype threads that pile up faster than anyone can read.

This repo was designed on the owner's behalf around four deliberate bets:

1. **Replace, don't accumulate.** Most learning systems fail because they only append. Here, nothing gets promoted as a habit or fundamental without asking *what older way it replaces* — and a monthly audit flags docs past their shelf life or referencing deprecated SDKs, specs, and archived repos.
2. **Bridge from AI-assisted shipping to owning engineering.** Using coding agents to ship working software is normal now. The real differentiator is owning what sits underneath: sharp specs before code, architecture boundaries, debugging, automated verification, and **evals** — instead of trusting plausible output.
3. **Anchor to primary sources, not noise.** Official specs, SDKs, changelogs, and maintained living repos come first. Hard weekly caps (`3` actions, `2` habit swaps, `1` thing to ignore, `5` jobs, `1` no-AI drill) protect attention from daily FOMO.
4. **Tie learning to real market demand.** Live India and Remote-Global AI Engineer JDs feed repeating skill signals straight back into the weekly focus, paired with an honest readiness gate before mass-applying.

---

<!-- RADAR:START -->
**Last Updated:** `2026-12-28` (W53) · **Staleness Flags:** `0` · **Matched Roles:** `13`

### This Week's Focus (Capped)

- **[T1 Release]** [`ag-ui-protocol/ag-ui` `release/2026-12-28`](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release/2026-12-28) — skim breaking changes only (both).
- **[T1 Release]** [`modelcontextprotocol/servers` `v2.10.0`](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0) — skim breaking changes only (ai-engineer).
- **[T1 Release]** [`openai/openai-agents-python` `v0.30.0`](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0) — skim breaking changes only (ai-engineer).

**This Week's Naked Drill:** Write a 1-page spec BEFORE opening Claude

**Top Repeating JD Skills:** `python` (9), `agents` (9)

→ Read full capped brief: [data/weekly_brief.md](./data/weekly_brief.md) | Live repo diff: [04-radar/upstream-diff.md](./04-radar/upstream-diff.md)
<!-- RADAR:END -->

---

## How to Use This Repo (30 Minutes / Week)

1. **Read the weekly brief** (auto-opened every Sunday as a GitHub Issue, also saved in [data/weekly_brief.md](./data/weekly_brief.md)).
   - Strictly capped: max **3** actions · **2** habit swaps · **1** hype item to ignore · **5** best-fit jobs · **1** "Explain / Build It Naked" drill.
2. **Do the 15–20 minute naked drill** with no AI writing the core logic — build real ownership, not borrowed confidence.
3. **Close the tab and build.** Don't read raw changelogs every day.

---

## Repository Map

| Path | What Lives Here |
| :--- | :--- |
| [01-baseline/ai-engineer.md](./01-baseline/ai-engineer.md) | The 20% of AI Engineering (Late 2026) that actually gets hired: Harness, MCP/A2A/AG-UI, Context/Memory, Evals |
| [01-baseline/modern-dev.md](./01-baseline/modern-dev.md) | Spec-driven, owning software development with coding agents (`AGENTS.md`, verification gates, spotting stale AI output) |
| [02-swaps/stop-doing.md](./02-swaps/stop-doing.md) | Explicit **Old Habit / Deprecated API → New Canonical Way** table |
| [02-swaps/ignore-list.md](./02-swaps/ignore-list.md) | Anti-FOMO list of hyped distractions you can safely skip |
| [03-jobs/criteria.md](./03-jobs/criteria.md) | India + Remote-Global role rubric & honest interview readiness gate |
| [03-jobs/market-signals.md](./03-jobs/market-signals.md) | Auto-updated top repeating JD skills & best-fit jobs |
| [04-radar/sources.yaml](./04-radar/sources.yaml) | Verified Tier 1/2/3 official specs, SDKs, practitioners, living repos, and deprecated pattern watch list |
| [04-radar/upstream-diff.md](./04-radar/upstream-diff.md) | Auto-updated release/archive/activity diff across tracked repos & feeds |
| [config/weekly-policy.json](./config/weekly-policy.json) | Hard caps, TTL rules, job scoring weights, and promotion gate |
| [AGENTS.md](./AGENTS.md) | Rules for AI coding agents editing this repository |

---

## How Automation Works (Free & Deterministic)

No paid LLM API key required by default. Everything runs on **GitHub Actions + Python 3.12**:

- **[`.github/workflows/weekly-brief.yml`](./.github/workflows/weekly-brief.yml)** (Sundays 10:00 UTC / 3:30 PM IST, or manual trigger)
  - Runs `scripts/fetch_radar.py` → checks Tier 1/2/3 repos & feeds for new releases, archive events, and recent posts.
  - Runs `scripts/fetch_jobs.py` → pulls keyless public job boards (Himalayas, Remotive, Arbeitnow) + Greenhouse boards, scores India/Remote-Global AI Engineer roles, extracts repeating JD skills.
  - Runs `scripts/audit_staleness.py` → flags docs past TTL or active docs mentioning deprecated SDKs/repos.
  - Runs `scripts/build_weekly_brief.py` → enforces weekly caps, refreshes this `README.md` dashboard, and opens **one** weekly brief issue.
- **[`.github/workflows/monthly-prune.yml`](./.github/workflows/monthly-prune.yml)** (1st of each month, 09:00 UTC)
  - Runs `scripts/audit_staleness.py` and opens a `staleness-audit` issue only if stale docs or deprecated patterns need pruning.

### Optional Future Upgrade: LLM Synthesis
If you later want plain-English AI summaries of release notes/JDs directly in the weekly issue, you can add a single optional step calling **Gemini API (`google-genai`)** or **Claude API** via a GitHub Actions secret — without changing the core data pipeline.

---

## Run Locally

```bash
pip install -r scripts/requirements.txt
python3 scripts/fetch_radar.py
python3 scripts/fetch_jobs.py
python3 scripts/audit_staleness.py
python3 scripts/build_weekly_brief.py
```
