#!/usr/bin/env python3
"""Fetch Applied AI / AI Engineer roles eligible for India or Remote-Global.

Scores each role honestly (Apply Now / Stretch / Skip) and aggregates repeating
JD skills to feed directly into the weekly learning brief.

Outputs:
  - data/jobs_snapshot.json
  - 03-jobs/market-signals.md
"""

from __future__ import annotations

import html
import json
import re
import sys
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCES_PATH = ROOT / "03-jobs" / "sources.yaml"
POLICY_PATH = ROOT / "config" / "weekly-policy.json"
SNAPSHOT_PATH = ROOT / "data" / "jobs_snapshot.json"
SIGNALS_MD_PATH = ROOT / "03-jobs" / "market-signals.md"

USER_AGENT = "ai-eng-radar/1.0 (+https://github.com/kbhatiya999/ai-eng-radar)"

ROLE_KEYWORDS = (
    "ai engineer",
    "applied ai",
    "llm engineer",
    "genai engineer",
    "generative ai",
    "agentic",
    "ai software engineer",
    "ml engineer",
    "machine learning engineer",
    "forward deployed",
    "ai platform",
)

CORE_SKILLS_DEFAULT = {
    "python",
    "typescript",
    "fastapi",
    "postgres",
    "docker",
    "ci/cd",
}


def strip_html(text: str) -> str:
    clean = re.sub(r"<[^>]+>", " ", html.unescape(text or ""))
    return re.sub(r"\s+", " ", clean).strip()


def http_get_json(url: str, timeout: int = 15) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def fetch_himalayas(url: str) -> list[dict[str, Any]]:
    data = http_get_json(url)
    jobs: list[dict[str, Any]] = []
    for item in data.get("jobs", []):
        restrictions = item.get("locationRestrictions") or []
        loc = ", ".join(restrictions) if restrictions else "Remote Worldwide"
        jobs.append(
            {
                "source": "Himalayas",
                "title": item.get("title", ""),
                "company": item.get("companyName", ""),
                "location": loc,
                "url": item.get("applicationLink") or item.get("guid") or "",
                "description": strip_html(item.get("description", "")),
                "remote": True,
            }
        )
    return jobs


def fetch_remotive(url: str) -> list[dict[str, Any]]:
    data = http_get_json(url)
    jobs: list[dict[str, Any]] = []
    for item in data.get("jobs", []):
        jobs.append(
            {
                "source": "Remotive",
                "title": item.get("title", ""),
                "company": item.get("company_name", ""),
                "location": item.get("candidate_required_location") or "Remote",
                "url": item.get("url", ""),
                "description": strip_html(item.get("description", "")),
                "remote": True,
            }
        )
    return jobs


def fetch_arbeitnow(url: str) -> list[dict[str, Any]]:
    data = http_get_json(url)
    jobs: list[dict[str, Any]] = []
    for item in data.get("data", []):
        jobs.append(
            {
                "source": "Arbeitnow",
                "title": item.get("title", ""),
                "company": item.get("company_name", ""),
                "location": item.get("location") or ("Remote" if item.get("remote") else ""),
                "url": item.get("url", ""),
                "description": strip_html(item.get("description", "")),
                "remote": bool(item.get("remote")),
            }
        )
    return jobs


def fetch_greenhouse(name: str, board: str) -> list[dict[str, Any]]:
    url = f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs?content=true"
    data = http_get_json(url)
    jobs: list[dict[str, Any]] = []
    for item in data.get("jobs", []):
        loc = (item.get("location") or {}).get("name", "")
        jobs.append(
            {
                "source": f"Greenhouse:{name}",
                "title": item.get("title", ""),
                "company": name,
                "location": loc,
                "url": item.get("absolute_url", ""),
                "description": strip_html(item.get("content", "")),
                "remote": "remote" in loc.lower(),
            }
        )
    return jobs


def fetch_ashby(name: str, board: str) -> list[dict[str, Any]]:
    url = f"https://api.ashbyhq.com/posting-api/job-board/{board}"
    data = http_get_json(url)
    jobs: list[dict[str, Any]] = []
    for item in data.get("jobs", []):
        if item.get("isListed") is False:
            continue
        locations: list[str] = []
        primary_loc = item.get("location")
        if primary_loc:
            locations.append(str(primary_loc))
        for sec in item.get("secondaryLocations") or []:
            sec_loc = sec.get("location") if isinstance(sec, dict) else None
            if sec_loc and str(sec_loc) not in locations:
                locations.append(str(sec_loc))
        loc = "; ".join(locations)
        workplace = str(item.get("workplaceType") or "").lower()
        desc = item.get("descriptionPlain") or strip_html(item.get("descriptionHtml", ""))
        jobs.append(
            {
                "source": f"Ashby:{name}",
                "title": item.get("title", ""),
                "company": name,
                "location": loc,
                "url": item.get("jobUrl") or item.get("applyUrl") or "",
                "description": desc,
                "remote": bool(item.get("isRemote")) or workplace == "remote" or "remote" in loc.lower(),
            }
        )
    return jobs


def contains_term(text: str, terms: tuple[str, ...] | list[str]) -> bool:
    for term in terms:
        pattern = r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, text):
            return True
    return False


def extract_skills(text: str, vocab: list[str]) -> list[str]:
    low = text.lower()
    found: list[str] = []
    for kw in vocab:
        pattern = r"(?<![a-z0-9])" + re.escape(kw.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, low):
            found.append(kw)
    return found


def score_job(job: dict[str, Any], policy: dict[str, Any]) -> dict[str, Any] | None:
    profile = policy["owner_profile"]
    scoring = policy["job_scoring"]
    title_low = job["title"].lower()
    loc_low = (job["location"] or "").lower()
    desc_low = (job["description"] or "").lower()
    full_text = f"{title_low} {desc_low}"

    # 1. Must match an AI engineering role title
    if not any(rk in title_low for rk in ROLE_KEYWORDS):
        return None

    # 2. Exclude non-target roles (PhD, research scientist, sales, etc.)
    if any(ex in title_low for ex in profile["excluded_role_patterns"]):
        return None

    # 3. Region check (India hubs or genuinely Remote-Global; exclude single-country non-India remotes)
    if any(ex in loc_low for ex in profile["excluded_only_regions"]):
        return None
    india_terms = (
        "india", "bengaluru", "bangalore", "hyderabad", "pune", "mumbai",
        "gurugram", "gurgaon", "noida", "delhi", "chennai",
    )
    india_hit = contains_term(loc_low, india_terms)
    global_remote = contains_term(
        loc_low,
        ("worldwide", "anywhere", "global", "apac", "remote - global", "remote (global)"),
    ) or loc_low.strip() == "remote"
    if not (india_hit or global_remote):
        return None

    skills = extract_skills(full_text, scoring["skill_keywords"])
    score = 20  # base for title + region match

    if any(k in title_low for k in ("applied ai", "ai engineer", "llm engineer", "agentic")):
        score += 20
    if india_hit:
        score += 15
    elif contains_term(loc_low, ("worldwide", "anywhere", "global", "apac")):
        score += 10

    # Reward production AI signals (evals, agents, RAG, tracing, tool calling)
    prod_signals = {"evals", "evaluation", "agents", "agentic", "rag", "retrieval", "mcp", "observability", "tracing", "guardrails", "structured outputs"}
    matched_prod = [s for s in skills if s in prod_signals]
    score += min(len(matched_prod) * 8, 32)

    # Reward general software engineering foundations
    if "python" in skills or "typescript" in skills:
        score += 8

    # Penalty for staff/principal/director/manager while transitioning to owning IC AI Engineer
    if any(lvl in title_low for lvl in ("staff", "principal", "director", "head of", "vp ", "manager", "mgr")):
        score -= 25

    score = max(0, min(100, score))
    if score >= scoring["apply_now_threshold"]:
        bucket = "Apply Now"
    elif score >= scoring["stretch_threshold"]:
        bucket = "Stretch"
    else:
        bucket = "Skip"

    gaps = [s for s in skills if s not in CORE_SKILLS_DEFAULT][:5]
    return {
        "source": job["source"],
        "company": job["company"],
        "title": job["title"],
        "location": job["location"] or "Unspecified",
        "url": job["url"],
        "score": score,
        "bucket": bucket,
        "skills": skills,
        "gap_skills": gaps,
    }


def render_signals_md(snapshot: dict[str, Any], max_jobs: int) -> str:
    lines = [
        "---",
        "status: CURRENT",
        "category: job-market",
        "ttl_days: 14",
        f'last_reviewed: "{snapshot["generated_at"][:10]}"',
        "---",
        "",
        "# Live Job Market Signals",
        "",
        f"> Auto-generated on `{snapshot['generated_at']}` from [03-jobs/sources.yaml](./sources.yaml).  ",
        f"> Scanned **{snapshot['raw_count']}** live postings → **{len(snapshot['matched_jobs'])}** matched target role & region rules.",
        "",
        "## Top Repeating Skills in Matching JDs",
        "",
    ]
    top_skills = snapshot.get("top_skills", [])
    if top_skills:
        lines += ["| Skill | Mentions | Share of Matched JDs |", "| :--- | ---: | ---: |"]
        denom = max(len(snapshot["matched_jobs"]), 1)
        for skill, count in top_skills[:12]:
            pct = round(100 * count / denom)
            lines.append(f"| `{skill}` | {count} | {pct}% |")
    else:
        lines.append("_Not enough matching JDs in this run to compute skill shares._")
    lines.append("")

    lines += [f"## Best-Fit Roles (Capped at Top {max_jobs})", ""]
    top_jobs = snapshot["matched_jobs"][:max_jobs]
    if top_jobs:
        lines += [
            "| Bucket | Score | Role | Company | Location | Skills to Highlight / Study |",
            "| :--- | :---: | :--- | :--- | :--- | :--- |",
        ]
        for j in top_jobs:
            skills_str = ", ".join(f"`{s}`" for s in j["skills"][:5]) or "—"
            lines.append(
                f"| **{j['bucket']}** | {j['score']} | [{j['title']}]({j['url']}) | "
                f"{j['company']} | {j['location']} | {skills_str} |"
            )
    else:
        lines.append("_No high-fit India/Remote-Global roles found in this snapshot. Check criteria or add more boards in `03-jobs/sources.yaml`._")
    lines.append("")

    source_stats = snapshot.get("source_stats", [])
    if source_stats:
        lines += [
            "## Source Signal Yield (For Self-Improving Curation)",
            "",
            "| Source | Raw Postings | Matched Roles | Status |",
            "| :--- | ---: | ---: | :--- |",
        ]
        for st in sorted(source_stats, key=lambda x: (-x["matched_count"], -x["raw_count"])):
            status = f"Error: {st['error'][:40]}" if st.get("error") else ("LOW YIELD" if st["matched_count"] == 0 else "OK")
            lines.append(f"| `{st['source']}` | {st['raw_count']} | {st['matched_count']} | {status} |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    sources = yaml.safe_load(SOURCES_PATH.read_text(encoding="utf-8"))
    policy = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
    max_jobs = int(policy["weekly_caps"].get("max_jobs", 5))

    raw_jobs: list[dict[str, Any]] = []
    source_stats_map: dict[str, dict[str, Any]] = {}

    for api in sources.get("public_apis", []):
        sname = api["name"]
        try:
            t = api["type"]
            if t == "himalayas":
                batch = fetch_himalayas(api["url"])
            elif t == "remotive":
                batch = fetch_remotive(api["url"])
            elif t == "arbeitnow":
                batch = fetch_arbeitnow(api["url"])
            else:
                batch = []
            print(f"  {sname}: {len(batch)} postings")
            raw_jobs.extend(batch)
            source_stats_map[sname] = {"source": sname, "raw_count": len(batch), "matched_count": 0, "error": None}
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError) as exc:
            print(f"[warn] job API failed {sname}: {exc}", file=sys.stderr)
            source_stats_map[sname] = {"source": sname, "raw_count": 0, "matched_count": 0, "error": str(exc)}

    for gh in sources.get("greenhouse_boards", []):
        sname = f"Greenhouse:{gh['name']}"
        try:
            batch = fetch_greenhouse(gh["name"], gh["board"])
            print(f"  {sname}: {len(batch)} postings")
            raw_jobs.extend(batch)
            source_stats_map[sname] = {"source": sname, "raw_count": len(batch), "matched_count": 0, "error": None}
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError) as exc:
            print(f"[warn] greenhouse failed {sname}: {exc}", file=sys.stderr)
            source_stats_map[sname] = {"source": sname, "raw_count": 0, "matched_count": 0, "error": str(exc)}

    for ab in sources.get("ashby_boards", []):
        sname = f"Ashby:{ab['name']}"
        try:
            batch = fetch_ashby(ab["name"], ab["board"])
            print(f"  {sname}: {len(batch)} postings")
            raw_jobs.extend(batch)
            source_stats_map[sname] = {"source": sname, "raw_count": len(batch), "matched_count": 0, "error": None}
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError) as exc:
            print(f"[warn] ashby failed {sname}: {exc}", file=sys.stderr)
            source_stats_map[sname] = {"source": sname, "raw_count": 0, "matched_count": 0, "error": str(exc)}

    seen_urls: set[str] = set()
    scored: list[dict[str, Any]] = []
    for job in raw_jobs:
        if not job.get("url") or job["url"] in seen_urls:
            continue
        result = score_job(job, policy)
        if result:
            seen_urls.add(job["url"])
            scored.append(result)
            if result["source"] in source_stats_map:
                source_stats_map[result["source"]]["matched_count"] += 1

    scored.sort(key=lambda j: j["score"], reverse=True)
    skill_counter: Counter[str] = Counter()
    for j in scored:
        skill_counter.update(j["skills"])

    now = datetime.now(timezone.utc)
    snapshot = {
        "generated_at": now.isoformat().replace("+00:00", "Z"),
        "raw_count": len(raw_jobs),
        "matched_jobs": scored,
        "top_skills": skill_counter.most_common(15),
        "source_stats": list(source_stats_map.values()),
    }

    SNAPSHOT_PATH.parent.mkdir(parents=True, exist_ok=True)
    SNAPSHOT_PATH.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    SIGNALS_MD_PATH.write_text(render_signals_md(snapshot, max_jobs), encoding="utf-8")
    print(f"Done: {len(scored)} matched AI Engineer roles from {len(raw_jobs)} postings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
