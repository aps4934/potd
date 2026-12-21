#!/usr/bin/env python3
"""Rebuild the root README.md index from daily_problems/*/metadata.json and topics/."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAILY_DIR = ROOT / "daily_problems"
TOPICS_DIR = ROOT / "topics"
README_PATH = ROOT / "README.md"


def topic_title(slug: str) -> str:
    return " ".join(part.capitalize() for part in slug.split("-"))


def load_daily_entries() -> list[dict]:
    entries = []
    if not DAILY_DIR.exists():
        return entries
    for meta_path in sorted(DAILY_DIR.glob("*/metadata.json"), reverse=True):
        with meta_path.open("r", encoding="utf-8") as f:
            entries.append(json.load(f))
    return entries


def collect_topics() -> list[tuple[str, int]]:
    items = []
    if not TOPICS_DIR.exists():
        return items
    for d in sorted(TOPICS_DIR.iterdir()):
        if not d.is_dir() or d.name.startswith("."):
            continue
        count = sum(1 for p in d.iterdir() if p.is_dir() and not p.name.startswith("."))
        items.append((d.name, count))
    return items


def build_readme(entries: list[dict], topics: list[tuple[str, int]]) -> str:
    lines = [
        "# LeetCode Problem of the Day (POTD)",
        "",
        "Automated archive of daily LeetCode challenges organized in **two places**:",
        "",
        "1. **By Date:** `daily_problems/YYYY-MM-DD/`",
        "2. **By Topic / Data Structure:** `topics/<topic-slug>/<id>-<title-slug>/`",
        "",
        "Each problem includes:",
        "- A **detailed explanation** (`README.md`) covering problem statement, intuition, step-by-step walkthrough, dry run, edge cases, and complexity comparison.",
        "- At least **3 distinct Python approaches** (`solution.py`) progressing from baseline/brute-force to optimal, with runnable local tests.",
        "",
        f"**Total Daily Problems Archived:** {len(entries)}",
        "",
        "---",
        "",
        "## Daily Problems Log",
        "",
    ]

    if entries:
        lines.extend([
            "| Date | # | Problem | Difficulty | Topics | Daily | Topic Folder(s) |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ])
        for e in entries:
            date = e["date"]
            qid = e["question_id"]
            title = e["title"]
            slug = e["title_slug"]
            url = e["url"]
            diff = e["difficulty"]
            topic_names = ", ".join(t["name"] for t in e.get("topics", []))
            topic_links = ", ".join(
                f"[{t['slug']}](topics/{t['slug']}/{qid}-{slug}/)"
                for t in e.get("topics", [])
            )
            lines.append(
                f"| {date} | {qid} | [{title}]({url}) | {diff} | {topic_names} | [Solution](daily_problems/{date}/) | {topic_links} |"
            )
    else:
        lines.append("_No problems archived yet._")

    lines.extend([
        "",
        "---",
        "",
        "## Topics / Data Structures Index",
        "",
        "| Topic | Problems | Folder |",
        "| --- | --- | --- |",
    ])
    for slug, count in topics:
        lines.append(f"| {topic_title(slug)} | {count} | [`topics/{slug}/`](topics/{slug}/) |")

    lines.extend([
        "",
        "---",
        "",
        "## Repository Structure",
        "",
        "```text",
        "potd/",
        "├── daily_problems/",
        "│   └── YYYY-MM-DD/",
        "│       ├── metadata.json",
        "│       ├── README.md          # Detailed explanation & dry run",
        "│       └── solution.py        # 3+ approaches + local tests",
        "├── topics/",
        "│   └── <topic-slug>/",
        "│       └── <id>-<title-slug>/",
        "│           ├── README.md      # Detailed explanation & dry run",
        "│           └── solution.py    # 3+ approaches + local tests",
        "├── scripts/",
        "│   ├── fetch_potd.py          # Fetches daily challenge via LeetCode GraphQL",
        "│   └── update_readme.py       # Rebuilds this root index",
        "└── README.md",
        "```",
        "",
    ])
    return "\n".join(lines)


def main() -> None:
    entries = load_daily_entries()
    topics = collect_topics()
    README_PATH.write_text(build_readme(entries, topics), encoding="utf-8")
    print(f"Updated {README_PATH} ({len(entries)} daily problems, {len(topics)} topics)")


if __name__ == "__main__":
    main()
