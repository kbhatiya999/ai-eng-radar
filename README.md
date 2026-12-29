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

## How It Runs (One System — No GitHub Actions)

Everything runs through **two Antigravity Cloud Automations** (`antigravity.google.com/remote/sidecars`), backed by 3 deterministic Python sensor scripts:

| Automation | Source Spec | Schedule (`Asia/Kolkata`) | What It Does |
| :--- | :--- | :--- | :--- |
| **Daily High-Signal Job & Alert Pulse** | [05-meta/automations/daily-pulse.md](./05-meta/automations/daily-pulse.md) | Daily, 9:00 AM IST | Low-noise check: only new `Apply Now` jobs, urgent breaking changes, or drift/To-Dos (otherwise 3-line quiet-day note). |
| **Weekly AI Eng Radar & Coach** | [05-meta/automations/weekly-radar.md](./05-meta/automations/weekly-radar.md) | Sundays, 4:00 PM IST | Runs the 3 sensor scripts, searches primary sources for **soft obsolescence & shifts**, prunes/adds sources, opens one PR, and outputs the capped weekly brief (+ **1st-Sunday deep prune & restructure**). |

> **Self-improving loop:** Each automation can edit `05-meta/automations/<id>.md` (bumping `version` while leaving `deployed_version` unchanged). `scripts/audit_staleness.py` flags drift automatically, and anything needing your hands outside Git lands in [05-meta/todo.md](./05-meta/todo.md).

---

## Repository Map

| Path | What Lives Here |
| :--- | :--- |
| [01-baseline/ai-engineer.md](./01-baseline/ai-engineer.md) | The 20% of AI Engineering (Late 2026) that actually gets hired: Harness, MCP/A2A/AG-UI, Context/Memory, Evals |
| [01-baseline/modern-dev.md](./01-baseline/modern-dev.md) | Spec-driven, owning software development with coding agents (`AGENTS.md`, verification gates, spotting stale AI output) |
| [02-swaps/stop-doing.md](./02-swaps/stop-doing.md) | Explicit **Old Habit / Fading Approach / Deprecated API → New Canonical Way** table |
| [02-swaps/ignore-list.md](./02-swaps/ignore-list.md) | Anti-FOMO list of hyped distractions you can safely skip |
| [03-jobs/criteria.md](./03-jobs/criteria.md) | India + Remote-Global role rubric & honest interview readiness gate |
| [03-jobs/market-signals.md](./03-jobs/market-signals.md) | Top repeating JD skills, best-fit jobs & **Source Signal Yield** |
| [04-radar/sources.yaml](./04-radar/sources.yaml) | Verified Tier 1/2/3 specs, SDKs, practitioners, living repos & deprecated watch list |
| [04-radar/upstream-diff.md](./04-radar/upstream-diff.md) | Release/archive/activity diff & **Feed Health** |
| [05-meta/automations/](./05-meta/automations/) | **Single source of truth** for Cloud Automations (`version` vs `deployed_version` drift tracked) |
| [05-meta/relevance-rubric.md](./05-meta/relevance-rubric.md) | Rubric for **soft obsolescence**, source pruning & repo self-reorganization |
| [05-meta/source-ledger.md](./05-meta/source-ledger.md) | Memory of kept, watched, and dropped sources across stateless runs |
| [05-meta/evolution-log.md](./05-meta/evolution-log.md) | Log of how the repo improves itself |
| [05-meta/todo.md](./05-meta/todo.md) | Action items requiring your hands outside Git |
| [config/weekly-policy.json](./config/weekly-policy.json) | Hard caps, TTL rules, job scoring weights, and promotion gate |
| [AGENTS.md](./AGENTS.md) | Self-improving agent contract + protected invariants |

---

## Run Sensors Manually

```bash
pip install -r scripts/requirements.txt
python3 scripts/fetch_radar.py
python3 scripts/fetch_jobs.py
python3 scripts/audit_staleness.py
```
