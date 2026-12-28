#!/usr/bin/env python3
"""Generate ONE capped weekly brief and refresh the README dashboard block.

Strictly enforces config/weekly-policy.json caps so the repo never turns into
an overwhelming feed.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
POLICY_PATH = ROOT / "config" / "weekly-policy.json"
RADAR_PATH = ROOT / "data" / "radar_snapshot.json"
JOBS_PATH = ROOT / "data" / "jobs_snapshot.json"
STALE_PATH = ROOT / "data" / "staleness_summary.json"
BRIEF_PATH = ROOT / "data" / "weekly_brief.md"
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- RADAR:START -->"
END_MARKER = "<!-- RADAR:END -->"

# Curated rotating drills anchored to systems the owner actually built.
DRILLS = [
    (
        "Explain your `jarvis-memory` flow on paper (no Claude)",
        "Draw how a message gets stored, retrieved, and injected into the prompt. Name 2 ways retrieval silently returns bad context and write 5 tiny test cases that would catch them.",
    ),
    (
        "Write a 1-page spec BEFORE opening Claude",
        "Pick one small feature. List numbered requirements, explicit out-of-scope items, and 1 misuse/failure case. Then tell Claude to plan first — reject any code before you approve the plan.",
    ),
    (
        "Audit 1 file Claude wrote for you",
        "Open a module in `jarvis` or `meta-template`. Trace every external API/library call and confirm none are deprecated. Explain what breaks if the API times out or returns malformed JSON.",
    ),
    (
        "Build a tiny eval harness naked (no frameworks)",
        "Write a 40-line Python script with 10 input/expected-behavior checks for a prompt or tool call. Run it against two prompts and record the pass rate.",
    ),
]


def load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def main() -> int:
    policy = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
    caps = policy["weekly_caps"]
    radar = load_json(RADAR_PATH)
    jobs = load_json(JOBS_PATH)
    stale = load_json(STALE_PATH)

    now = datetime.now(timezone.utc)
    week_num = now.isocalendar().week
    date_str = now.strftime("%Y-%m-%d")

    # 1. Pick up to max_learn_actions highest-signal items (Tier 1 releases first, then Tier 1/2 posts)
    learn_items: list[str] = []
    diffs = radar.get("diffs", {})
    for repo in diffs.get("newly_archived", []):
        if len(learn_items) < caps["max_learn_actions"]:
            learn_items.append(f"**Deprecation Alert:** `{repo}` was archived upstream — check your notes/code.")

    recent_releases = [
        r
        for r in radar.get("repos", [])
        if r.get("ok") and r.get("tier") == 1 and (r.get("latest_release") or {}).get("is_recent")
    ]
    recent_releases.sort(key=lambda x: x["latest_release"].get("published_at") or "", reverse=True)
    for r in recent_releases:
        if len(learn_items) >= caps["max_learn_actions"]:
            break
        rel = r["latest_release"]
        learn_items.append(
            f"**[T1 Release]** [`{r['repo']}` `{rel['tag']}`]({rel['url']}) — skim breaking changes only ({r['lens']})."
        )

    feeds = sorted(
        radar.get("feed_items", []),
        key=lambda x: (x.get("tier", 9), "" if x.get("published_at") else "z"),
    )
    for item in feeds:
        if len(learn_items) >= caps["max_learn_actions"]:
            break
        learn_items.append(f"**[T{item['tier']} · {item['source']}]** [{item['title']}]({item['url']})")

    if not learn_items:
        learn_items.append("Quiet week upstream — finish your current baseline section in `01-baseline/`.")

    # 2. Top JD skills (capped)
    top_skills = jobs.get("top_skills", [])[: caps["max_top_jd_skills"]]
    # 3. Best-fit jobs (capped, with max 2 per company for diversity)
    top_jobs: list[dict[str, Any]] = []
    company_counts: dict[str, int] = {}
    for j in jobs.get("matched_jobs", []):
        comp = j.get("company", "").lower()
        if company_counts.get(comp, 0) >= 2:
            continue
        top_jobs.append(j)
        company_counts[comp] = company_counts.get(comp, 0) + 1
        if len(top_jobs) >= caps["max_jobs"]:
            break
    # 4. Rotating "Build / Explain It Naked" drill
    drill_title, drill_body = DRILLS[week_num % len(DRILLS)]
    repo_blob = "https://github.com/kbhatiya999/ai-eng-radar/blob/main"

    brief_lines = [
        f"# Weekly AI Eng Radar — {date_str} (W{week_num})",
        "",
        f"> **Hard cap enforced:** max {caps['max_learn_actions']} actions · {caps['max_swaps']} swaps · "
        f"{caps['max_ignore_items']} ignore · {caps['max_jobs']} jobs · {caps['max_naked_drills']} naked drill.  ",
        "> Spend **30 minutes** on this, then close the tab and build.",
        "",
        "## 1. Learn / Check This Week (Max 3)",
        "",
    ]
    for i, item in enumerate(learn_items[: caps["max_learn_actions"]], 1):
        brief_lines.append(f"{i}. {item}")
    brief_lines.append("")

    brief_lines += [
        "## 2. Old Habit → New Way (Reminder)",
        "",
        f"Review [02-swaps/stop-doing.md]({repo_blob}/02-swaps/stop-doing.md) — pick **2** swaps you still slip into:",
        "- Stop **vibe-coding large PRs** → write a **1-page spec + test checklist** before prompting.",
        "- Stop **tweaking prompts by vibes** → add a **10-case eval check** so you actually know if a change improved quality.",
        "",
        "## 3. Noise You Can Safely Ignore This Week (Max 1)",
        "",
        f"- Any viral demo/repo this week that doesn't ship evals, tests, or a real problem you have right now. See [02-swaps/ignore-list.md]({repo_blob}/02-swaps/ignore-list.md).",
        "",
        "## 4. One 'Explain / Build It Naked' Drill (15–20 min, No AI Writing Core Logic)",
        "",
        f"**{drill_title}**  ",
        drill_body,
        "",
        "## 5. Best-Fit Jobs & Market Skills (Max 5)",
        "",
    ]

    if top_skills:
        skill_str = ", ".join(f"`{s}` ({c} JDs)" for s, c in top_skills)
        brief_lines.append(f"**Top repeating JD skills this week:** {skill_str}")
        brief_lines.append("")

    if top_jobs:
        brief_lines += [
            "| Bucket | Score | Role | Company | Location |",
            "| :--- | :---: | :--- | :--- | :--- |",
        ]
        for j in top_jobs:
            brief_lines.append(
                f"| **{j['bucket']}** | {j['score']} | [{j['title']}]({j['url']}) | {j['company']} | {j['location']} |"
            )
    else:
        brief_lines.append(f"_No high-fit India/Remote-Global matches in this run — see [03-jobs/market-signals.md]({repo_blob}/03-jobs/market-signals.md)._")
    brief_lines.append("")

    stale_count = stale.get("total_issues", 0)
    brief_lines += [
        "---",
        f"Staleness audit: **{stale_count}** item(s) flagged · Full diff: [04-radar/upstream-diff.md]({repo_blob}/04-radar/upstream-diff.md)",
        "",
    ]

    BRIEF_PATH.parent.mkdir(parents=True, exist_ok=True)
    BRIEF_PATH.write_text("\n".join(brief_lines), encoding="utf-8")

    # Update README dashboard block if markers exist
    if README_PATH.exists():
        readme = README_PATH.read_text(encoding="utf-8")
        if START_MARKER in readme and END_MARKER in readme:
            block_lines = [
                START_MARKER,
                f"**Last Updated:** `{date_str}` (W{week_num}) · **Staleness Flags:** `{stale_count}` · **Matched Roles:** `{len(jobs.get('matched_jobs', []))}`",
                "",
                "### This Week's Focus (Capped)",
                "",
            ]
            for item in learn_items[: caps["max_learn_actions"]]:
                block_lines.append(f"- {item}")
            block_lines += [
                "",
                f"**This Week's Naked Drill:** {drill_title}",
                "",
            ]
            if top_skills:
                block_lines.append(
                    "**Top Repeating JD Skills:** " + ", ".join(f"`{s}` ({c})" for s, c in top_skills)
                )
                block_lines.append("")
            block_lines.append("→ Read full capped brief: [data/weekly_brief.md](./data/weekly_brief.md) | Live repo diff: [04-radar/upstream-diff.md](./04-radar/upstream-diff.md)")
            block_lines.append(END_MARKER)

            updated = re.sub(
                rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
                "\n".join(block_lines),
                readme,
                flags=re.DOTALL,
            )
            README_PATH.write_text(updated, encoding="utf-8")

    print(f"Built weekly brief ({date_str}, W{week_num}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
