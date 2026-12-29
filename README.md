# ai-eng-radar

> A **diff-and-deprecate** living playbook and weekly automation for transitioning from AI-assisted coding to **owning modern software development** and **Applied AI Engineering** — built to *prune stale habits*, not hoard links.

## Why I Built This

I'm a software developer preparing to move into an **Applied AI Engineer** role — and I'm being honest with myself about where I actually am right now.

In my current role, I've realized I've been stuck in older, weaker habits of building software. I've shipped real projects with Claude's help, which is great for getting things moving, but it's not the same as truly owning the fundamentals, the architecture, the debugging, and the verification underneath. And for the AI Engineer role I'm aiming for, I'm starting close to zero.

Trying to catch up through daily AI news, viral threads, and giant "awesome" lists only makes it worse — they pile up old and new advice together until everything contradicts itself and goes stale in a month.

So I built this repo to force a different system on myself:

1. **Replace old ways, don't just pile up new ones.** Whenever a better practice, spec, or SDK replaces an old one, the old one gets marked as deprecated and dropped. A monthly audit checks for docs past their shelf life, archived repos, and outdated APIs.
2. **Go from prompting software to owning it.** Using coding agents is normal now. What I need to build is the muscle underneath: writing clear specs before prompting, spotting when an agent pulls a stale pattern, verifying with real tests and **evals**, and being able to explain my systems without AI carrying me.
3. **Stick to credible sources and hard caps.** Official specs, SDKs, changelogs, and actively maintained repos come first. Every weekly brief is capped (`3` things to learn, `2` habit swaps, `1` thing to ignore, `5` jobs, `1` no-AI drill) so I spend 30 minutes learning and the rest actually building.
4. **Stay grounded in the real job market.** Pulling live India and Remote-Global AI Engineer JDs shows which skills hiring managers actually repeat — and keeps me honest about whether I'm ready before mass-applying.

---

<!-- RADAR:START -->
**Last Updated:** `2026-12-29` (W53) · **Staleness Flags:** `2` · **Matched Roles:** `13`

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

1. **Check [05-meta/todo.md](./05-meta/todo.md)** first — only if an automation needs something from you outside Git (e.g., updating a Cloud Automation prompt/schedule in Antigravity Web).
2. **Read the weekly brief** from your **Antigravity Cloud Automation** (Sundays 4:00 PM IST; raw snapshot also saved in [data/weekly_brief.md](./data/weekly_brief.md)).
   - Strictly capped: max **3** actions · **2** habit swaps · **1** hype item to ignore · **5** best-fit jobs · **1** "Explain / Build It Naked" drill.
3. **Do the 15–20 minute naked drill** with no AI writing the core logic — build real ownership, not borrowed confidence.
4. **Close the tab and build.** Don't read raw changelogs every day.

---

## Repository Map

| Path | What Lives Here |
| :--- | :--- |
| [01-baseline/ai-engineer.md](./01-baseline/ai-engineer.md) | The 20% of AI Engineering (Late 2026) that actually gets hired: Harness, MCP/A2A/AG-UI, Context/Memory, Evals |
| [01-baseline/modern-dev.md](./01-baseline/modern-dev.md) | Spec-driven, owning software development with coding agents (`AGENTS.md`, verification gates, spotting stale AI output) |
| [02-swaps/stop-doing.md](./02-swaps/stop-doing.md) | Explicit **Old Habit / Fading Approach / Deprecated API → New Canonical Way** table |
| [02-swaps/ignore-list.md](./02-swaps/ignore-list.md) | Anti-FOMO list of hyped distractions you can safely skip |
| [03-jobs/criteria.md](./03-jobs/criteria.md) | India + Remote-Global role rubric & honest interview readiness gate |
| [03-jobs/market-signals.md](./03-jobs/market-signals.md) | Auto-updated top repeating JD skills, best-fit jobs & **Source Signal Yield** |
| [04-radar/sources.yaml](./04-radar/sources.yaml) | Verified Tier 1/2/3 official specs, SDKs, practitioners, living repos, and deprecated pattern watch list |
| [04-radar/upstream-diff.md](./04-radar/upstream-diff.md) | Auto-updated release/archive/activity diff & **Feed Health** across tracked sources |
| [05-meta/relevance-rubric.md](./05-meta/relevance-rubric.md) | Judgment rubric for **soft obsolescence** (`RISING` / `CANONICAL` / `FADING` / `DEPRECATED`), source pruning & repo self-reorganization |
| [05-meta/source-ledger.md](./05-meta/source-ledger.md) | Memory of kept, watched, and dropped sources across stateless runs |
| [05-meta/evolution-log.md](./05-meta/evolution-log.md) | Log of how the repo improves its own structure, sources, and scripts |
| [05-meta/todo.md](./05-meta/todo.md) | Action items that require your hands outside Git (UI prompts/schedules/secrets) |
| [05-meta/automations/](./05-meta/automations/) | **Versioned source of truth** for Antigravity Cloud Automations (`version` vs `deployed_version` drift tracked automatically) |
| [05-meta/automation-prompts.md](./05-meta/automation-prompts.md) | Index & sync guide for `05-meta/automations/` |
| [config/weekly-policy.json](./config/weekly-policy.json) | Hard caps, TTL rules, job scoring weights, and promotion gate |
| [AGENTS.md](./AGENTS.md) | Self-improving agent contract + protected invariants |

---

## How Automation Works (Silent Sensors + Self-Improving Brain)

GitHub Actions alone cannot judge *soft obsolescence* ("nothing officially killed X, the industry just moved on to Y"). So the work is split cleanly:

1. **Silent Sensors — GitHub Actions (free, deterministic, no issue spam)**
   - **[`.github/workflows/weekly-brief.yml`](./.github/workflows/weekly-brief.yml)** (Sundays 10:00 UTC / 3:30 PM IST): refreshes repo/feed telemetry (`feed_stats`), live India/Remote-India job telemetry (`source_stats`), TTL checks, and dashboard metrics silently.
   - **[`.github/workflows/monthly-prune.yml`](./.github/workflows/monthly-prune.yml)** (1st of month, 09:00 UTC / 2:30 PM IST): refreshes `data/staleness_report.md` silently to feed the 1st-Sunday deep prune.
2. **Self-Improving Brain — Antigravity Cloud Automations (Gemini Pro)**
   - Runs **daily** (low-noise pulse) and **weekly** (Sundays 4:00 PM IST, with a 1st-Sunday deep prune), using the versioned specs in [05-meta/automations/](./05-meta/automations/) (indexed at [05-meta/automation-prompts.md](./05-meta/automation-prompts.md)).
   - Reads raw telemetry + searches primary sources for **real market shifts**, drops dead/low-yield sources, adds stronger ones, reorganizes folders/scripts via PR, updates [05-meta/source-ledger.md](./05-meta/source-ledger.md) & [05-meta/evolution-log.md](./05-meta/evolution-log.md), and drops any UI/account action into [05-meta/todo.md](./05-meta/todo.md).

---

## Run Locally

```bash
pip install -r scripts/requirements.txt
python3 scripts/fetch_radar.py
python3 scripts/fetch_jobs.py
python3 scripts/audit_staleness.py
python3 scripts/build_weekly_brief.py
```
