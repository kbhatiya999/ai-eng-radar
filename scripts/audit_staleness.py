#!/usr/bin/env python3
"""Audit the playbook for stale docs (past TTL) and deprecated API references.

Outputs:
  - data/staleness_report.md
  - data/staleness_summary.json
"""

from __future__ import annotations

import json
import re
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCES_PATH = ROOT / "04-radar" / "sources.yaml"
REPORT_PATH = ROOT / "data" / "staleness_report.md"
SUMMARY_PATH = ROOT / "data" / "staleness_summary.json"

SCAN_DIRS = ("01-baseline", "02-swaps", "03-jobs", "04-radar", "05-meta")
# These folders intentionally explain deprecated/dropped patterns so we skip them for pattern hits.
DEPRECATION_SKIP_DIRS = ("02-swaps", "04-radar", "05-meta")


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    match = re.match(r"^---\n(.*?)\n---\n?", text, re.DOTALL)
    if not match:
        return {}, text
    try:
        meta = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        meta = {}
    return meta if isinstance(meta, dict) else {}, text[match.end() :]


def main() -> int:
    sources = yaml.safe_load(SOURCES_PATH.read_text(encoding="utf-8"))
    deprecated = sources.get("deprecated_patterns", [])
    today = datetime.now(timezone.utc).date()

    overdue_docs: list[dict[str, Any]] = []
    missing_fm: list[str] = []
    dep_hits: list[dict[str, Any]] = []

    for dirname in SCAN_DIRS:
        folder = ROOT / dirname
        if not folder.exists():
            continue
        for md in sorted(folder.rglob("*.md")):
            rel = md.relative_to(ROOT).as_posix()
            text = md.read_text(encoding="utf-8")
            meta, body = parse_frontmatter(text)
            if not meta or "last_reviewed" not in meta or "ttl_days" not in meta:
                missing_fm.append(rel)
            else:
                try:
                    reviewed = date.fromisoformat(str(meta["last_reviewed"]))
                    ttl = int(meta["ttl_days"])
                    age = (today - reviewed).days
                    if age > ttl:
                        overdue_docs.append(
                            {"file": rel, "age_days": age, "ttl_days": ttl, "status": meta.get("status", "")}
                        )
                except (ValueError, TypeError):
                    missing_fm.append(rel)

            if dirname not in DEPRECATION_SKIP_DIRS:
                low_body = body.lower()
                for item in deprecated:
                    pat = item["pattern"].lower()
                    if pat in low_body:
                        dep_hits.append(
                            {
                                "file": rel,
                                "pattern": item["pattern"],
                                "replacement": item["replacement"],
                                "since": item.get("since", ""),
                            }
                        )

    total_issues = len(overdue_docs) + len(missing_fm) + len(dep_hits)
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "total_issues": total_issues,
        "overdue_docs": overdue_docs,
        "missing_frontmatter": missing_fm,
        "deprecated_hits": dep_hits,
    }

    lines = [
        "# Staleness & Deprecation Audit",
        "",
        f"> Generated on `{summary['generated_at']}` — **{total_issues}** item(s) need attention.",
        "",
    ]

    if overdue_docs:
        lines += ["## Overdue Documents (Past TTL)", ""]
        lines += ["| File | Age | TTL | Status |", "| :--- | ---: | ---: | :--- |"]
        for d in overdue_docs:
            lines.append(f"| `{d['file']}` | {d['age_days']}d | {d['ttl_days']}d | {d['status']} |")
        lines.append("")

    if dep_hits:
        lines += ["## Deprecated Pattern References in Active Docs", ""]
        lines += ["| File | Deprecated Pattern | Replace With | Since |", "| :--- | :--- | :--- | :--- |"]
        for h in dep_hits:
            lines.append(f"| `{h['file']}` | `{h['pattern']}` | {h['replacement']} | {h['since']} |")
        lines.append("")

    if missing_fm:
        lines += ["## Missing/Invalid Frontmatter", ""]
        for f in missing_fm:
            lines.append(f"- `{f}`")
        lines.append("")

    if total_issues == 0:
        lines.append("All active playbook docs are within TTL and contain zero tracked deprecated references.")
        lines.append("")

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Audit complete: {total_issues} issue(s) found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
