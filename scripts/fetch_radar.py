#!/usr/bin/env python3
"""Fetch Tier 1/2/3 radar signals from GitHub repos and RSS/Atom feeds.

Tracks diffs against the previous snapshot (newly archived repos, new releases,
inactive repos, and recent high-signal posts) and writes:
  - data/radar_snapshot.json
  - 04-radar/upstream-diff.md
"""

from __future__ import annotations

import email.utils
import json
import os
import sys
import shutil
import subprocess
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCES_PATH = ROOT / "04-radar" / "sources.yaml"
POLICY_PATH = ROOT / "config" / "weekly-policy.json"
SNAPSHOT_PATH = ROOT / "data" / "radar_snapshot.json"
DIFF_MD_PATH = ROOT / "04-radar" / "upstream-diff.md"

USER_AGENT = "ai-eng-radar/1.0 (+https://github.com/kbhatiya999/ai-eng-radar)"


def parse_iso(dt_str: str | None) -> datetime | None:
    if not dt_str:
        return None
    s = dt_str.strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(s)
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except ValueError:
        pass
    try:
        dt = email.utils.parsedate_to_datetime(s)
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return None


def http_get(url: str, headers: dict[str, str] | None = None, timeout: int = 15) -> bytes:
    req_headers = {"User-Agent": USER_AGENT}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def github_headers() -> dict[str, str]:
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def github_get_json(endpoint: str, hdrs: dict[str, str]) -> dict[str, Any]:
    url = f"https://api.github.com/{endpoint.lstrip('/')}"
    try:
        return json.loads(http_get(url, hdrs))
    except urllib.error.HTTPError as exc:
        # Local runs without GITHUB_TOKEN can fall back to the authenticated gh CLI.
        if exc.code == 403 and "Authorization" not in hdrs and shutil.which("gh"):
            res = subprocess.run(
                ["gh", "api", endpoint.lstrip("/")],
                capture_output=True,
                text=True,
                timeout=15,
            )
            if res.returncode == 0 and res.stdout.strip():
                return json.loads(res.stdout)
        raise


def fetch_repo(entry: dict[str, Any], release_cutoff: datetime) -> dict[str, Any]:
    slug = entry["repo"]
    hdrs = github_headers()
    meta: dict[str, Any] = {
        "repo": slug,
        "tier": entry.get("tier", 3),
        "category": entry.get("category", "other"),
        "lens": entry.get("lens", "both"),
        "why": entry.get("why", ""),
        "ok": False,
    }
    try:
        data = github_get_json(f"repos/{slug}", hdrs)
        meta.update(
            {
                "ok": True,
                "stars": data.get("stargazers_count", 0),
                "archived": bool(data.get("archived", False)),
                "pushed_at": data.get("pushed_at"),
                "description": (data.get("description") or "").strip(),
                "url": data.get("html_url", f"https://github.com/{slug}"),
            }
        )
    except (urllib.error.URLError, TimeoutError, subprocess.SubprocessError, json.JSONDecodeError) as exc:
        meta["error"] = str(exc)
        return meta

    # Latest release (optional — many cookbook/spec repos don't cut formal releases)
    try:
        rel = github_get_json(f"repos/{slug}/releases/latest", hdrs)
        pub = parse_iso(rel.get("published_at"))
        meta["latest_release"] = {
            "tag": rel.get("tag_name", ""),
            "name": (rel.get("name") or rel.get("tag_name") or "").strip(),
            "published_at": rel.get("published_at"),
            "url": rel.get("html_url", f"https://github.com/{slug}/releases"),
            "is_recent": bool(pub and pub >= release_cutoff),
        }
    except urllib.error.HTTPError as exc:
        if exc.code != 404:
            meta["release_error"] = f"HTTP {exc.code}"
    except (urllib.error.URLError, TimeoutError, subprocess.SubprocessError, json.JSONDecodeError) as exc:
        meta["release_error"] = str(exc)

    return meta


def _strip_ns(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def fetch_feed(feed: dict[str, Any], feed_cutoff: datetime, max_items: int = 5) -> tuple[list[dict[str, Any]], str | None]:
    items: list[dict[str, Any]] = []
    try:
        raw = http_get(feed["url"])
        root = ET.fromstring(raw)
    except (urllib.error.URLError, TimeoutError, ET.ParseError) as exc:
        print(f"[warn] feed failed {feed['name']}: {exc}", file=sys.stderr)
        return items, str(exc)

    for elem in root.iter():
        tag = _strip_ns(elem.tag)
        if tag not in ("item", "entry"):
            continue
        title = ""
        link = ""
        pub_raw = ""
        for child in elem:
            ctag = _strip_ns(child.tag)
            if ctag == "title" and child.text and not title:
                title = " ".join(child.text.split())
            elif ctag == "link" and not link:
                href = child.attrib.get("href")
                rel = child.attrib.get("rel", "alternate")
                if href and rel in ("alternate", ""):
                    link = href.strip()
                elif child.text:
                    link = child.text.strip()
            elif ctag in ("pubDate", "published", "updated", "date") and child.text and not pub_raw:
                pub_raw = child.text.strip()

        pub_dt = parse_iso(pub_raw)
        if pub_dt and pub_dt < feed_cutoff:
            continue
        if not title or not link:
            continue
        items.append(
            {
                "source": feed["name"],
                "tier": feed.get("tier", 2),
                "lens": feed.get("lens", "both"),
                "title": title[:160],
                "url": link,
                "published_at": pub_dt.isoformat() if pub_dt else "",
            }
        )
        if len(items) >= max_items:
            break

    return items, None


def render_diff_md(snapshot: dict[str, Any], diffs: dict[str, Any], inactive_days: int) -> str:
    lines: list[str] = [
        "---",
        "status: CURRENT",
        "category: radar-diff",
        "ttl_days: 14",
        f'last_reviewed: "{snapshot["generated_at"][:10]}"',
        "---",
        "",
        "# Upstream Radar Diff",
        "",
        f"> Auto-generated on `{snapshot['generated_at']}` from [sources.yaml](./sources.yaml).  ",
        "> **Why this exists:** What respected maintainers *release, archive, or stop pushing* is a stronger signal than social-media hype.",
        "",
    ]

    if diffs["newly_archived"]:
        lines += ["## Alert: Newly Archived Repos (Stop Building On These)", ""]
        for r in diffs["newly_archived"]:
            lines.append(f"- **`{r}`** was archived since the previous snapshot.")
        lines.append("")

    if diffs["new_releases"]:
        lines += ["## New Releases Since Last Snapshot", ""]
        for rel in diffs["new_releases"]:
            lines.append(
                f"- **`{rel['repo']}`** → [`{rel['tag']}`]({rel['url']}) "
                f"({(rel.get('published_at') or '')[:10]})"
            )
        lines.append("")

    recent_releases = [
        r for r in snapshot["repos"] if r.get("ok") and (r.get("latest_release") or {}).get("is_recent")
    ]
    lines += ["## Recent Releases (Last 14 Days)", ""]
    if recent_releases:
        lines += [
            "| Repo | Tier | Lens | Release | Date |",
            "| :--- | :---: | :--- | :--- | :--- |",
        ]
        for r in sorted(
            recent_releases,
            key=lambda x: x["latest_release"].get("published_at") or "",
            reverse=True,
        ):
            rel = r["latest_release"]
            lines.append(
                f"| [{r['repo']}]({r['url']}) | T{r['tier']} | {r['lens']} | "
                f"[`{rel['tag']}`]({rel['url']}) | {(rel.get('published_at') or '')[:10]} |"
            )
    else:
        lines.append("_No formal releases in the last 14 days (check push dates below)._")
    lines.append("")

    lines += ["## Tracked Repository Health", ""]
    lines += [
        "| Repo | Tier | Category | Stars | Last Push | Status |",
        "| :--- | :---: | :--- | ---: | :--- | :--- |",
    ]
    now = parse_iso(snapshot["generated_at"]) or datetime.now(timezone.utc)
    for r in sorted(snapshot["repos"], key=lambda x: (x.get("tier", 9), -(x.get("stars") or 0))):
        if not r.get("ok"):
            lines.append(f"| `{r['repo']}` | T{r['tier']} | {r['category']} | — | — | Fetch error |")
            continue
        pushed = parse_iso(r.get("pushed_at"))
        age_days = (now - pushed).days if pushed else 9999
        if r.get("archived"):
            status = "ARCHIVED"
        elif age_days > inactive_days:
            status = f"STALE ({age_days}d)"
        else:
            status = "ACTIVE"
        delta = diffs["star_deltas"].get(r["repo"])
        star_str = f"{r['stars']:,}" + (f" ({delta:+d})" if delta else "")
        lines.append(
            f"| [{r['repo']}]({r['url']}) | T{r['tier']} | {r['category']} | "
            f"{star_str} | {(r.get('pushed_at') or '')[:10]} | {status} |"
        )
    lines.append("")

    lines += ["## Recent High-Signal Posts (Last 14 Days)", ""]
    feeds = sorted(
        snapshot["feed_items"],
        key=lambda x: (x.get("tier", 9), x.get("published_at") or ""),
        reverse=False,
    )
    # Sort newest first within each tier
    feeds = sorted(
        snapshot["feed_items"],
        key=lambda x: x.get("published_at") or "",
        reverse=True,
    )
    if feeds:
        for item in feeds[:25]:
            dt = (item.get("published_at") or "")[:10]
            lines.append(
                f"- **[T{item['tier']} · {item['source']}]** [{item['title']}]({item['url']}) "
                f"— `{dt or 'recent'}` ({item['lens']})"
            )
    else:
        lines.append("_No new feed posts in the lookback window._")
    lines.append("")

    feed_stats = snapshot.get("feed_stats", [])
    if feed_stats:
        lines += [
            "## Feed Health (For Self-Improving Curation)",
            "",
            "| Feed | Tier | Recent Items | Status |",
            "| :--- | :---: | ---: | :--- |",
        ]
        for fs in feed_stats:
            status = f"Error: {fs['error'][:40]}" if fs.get("error") else ("SILENT" if fs["item_count"] == 0 else "OK")
            lines.append(f"| `{fs['source']}` | T{fs['tier']} | {fs['item_count']} | {status} |")
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    sources = yaml.safe_load(SOURCES_PATH.read_text(encoding="utf-8"))
    policy = json.loads(POLICY_PATH.read_text(encoding="utf-8"))

    now = datetime.now(timezone.utc)
    rel_days = int(policy["staleness"].get("release_lookback_days", 14))
    feed_days = int(policy["staleness"].get("feed_lookback_days", 14))
    inactive_days = int(policy["staleness"].get("repo_inactive_warning_days", 180))

    release_cutoff = now - timedelta(days=rel_days)
    feed_cutoff = now - timedelta(days=feed_days)

    prev: dict[str, Any] = {}
    if SNAPSHOT_PATH.exists():
        try:
            prev = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            prev = {}
    prev_repos = {r["repo"]: r for r in prev.get("repos", []) if r.get("ok")}

    print(f"Fetching {len(sources.get('repos', []))} GitHub repos...")
    repos = [fetch_repo(entry, release_cutoff) for entry in sources.get("repos", [])]

    print(f"Fetching {len(sources.get('feeds', []))} RSS/Atom feeds...")
    feed_items: list[dict[str, Any]] = []
    feed_stats: list[dict[str, Any]] = []
    for feed in sources.get("feeds", []):
        items, err = fetch_feed(feed, feed_cutoff)
        feed_items.extend(items)
        feed_stats.append(
            {
                "source": feed["name"],
                "tier": feed.get("tier", 2),
                "url": feed["url"],
                "item_count": len(items),
                "error": err,
            }
        )

    newly_archived: list[str] = []
    new_releases: list[dict[str, Any]] = []
    star_deltas: dict[str, int] = {}

    for r in repos:
        if not r.get("ok"):
            continue
        old = prev_repos.get(r["repo"])
        if old:
            if r.get("archived") and not old.get("archived"):
                newly_archived.append(r["repo"])
            old_tag = (old.get("latest_release") or {}).get("tag")
            new_rel = r.get("latest_release") or {}
            if new_rel.get("tag") and new_rel.get("tag") != old_tag:
                new_releases.append({"repo": r["repo"], **new_rel})
            diff_stars = int(r.get("stars", 0)) - int(old.get("stars", 0))
            if diff_stars != 0:
                star_deltas[r["repo"]] = diff_stars

    diffs = {
        "newly_archived": newly_archived,
        "new_releases": new_releases,
        "star_deltas": star_deltas,
    }

    snapshot = {
        "generated_at": now.isoformat().replace("+00:00", "Z"),
        "repos": repos,
        "feed_items": feed_items,
        "feed_stats": feed_stats,
        "diffs": diffs,
    }

    SNAPSHOT_PATH.parent.mkdir(parents=True, exist_ok=True)
    SNAPSHOT_PATH.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    DIFF_MD_PATH.write_text(render_diff_md(snapshot, diffs, inactive_days), encoding="utf-8")

    ok_count = sum(1 for r in repos if r.get("ok"))
    print(f"Done: {ok_count}/{len(repos)} repos ok, {len(feed_items)} recent feed items.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
