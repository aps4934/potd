#!/usr/bin/env python3
"""Rebuild the root README.md showcase from daily_problems/*/metadata.json and topics/."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAILY_DIR = ROOT / "daily_problems"
TOPICS_DIR = ROOT / "topics"
README_PATH = ROOT / "README.md"

DIFF_BADGE = {
    "Easy": "🟢 Easy",
    "Medium": "🟡 Medium",
    "Hard": "🔴 Hard",
}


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


def build_topics_grid(topics: list[tuple[str, int]], cols: int = 3) -> list[str]:
    header = "| " + " | ".join(["Topic (Count)"] * cols) + " |"
    sep = "| " + " | ".join([":---"] * cols) + " |"
    rows = [header, sep]
    cells = [
        f"[**{topic_title(slug)}**](topics/{slug}/) `{count}`"
        for slug, count in topics
    ]
    for i in range(0, len(cells), cols):
        chunk = cells[i : i + cols]
        while len(chunk) < cols:
            chunk.append("")
        rows.append("| " + " | ".join(chunk) + " |")
    return rows


def build_readme(entries: list[dict], topics: list[tuple[str, int]]) -> str:
    total = len(entries)
    easy = sum(1 for e in entries if e.get("difficulty") == "Easy")
    medium = sum(1 for e in entries if e.get("difficulty") == "Medium")
    hard = sum(1 for e in entries if e.get("difficulty") == "Hard")
    topic_count = len(topics)

    lines = [
        '<p align="center">',
        '  <img src="assets/banner_3d.svg" alt="LeetCode POTD — Daily Challenges, 3+ Python Approaches, 3D Visual Explanations" width="100%" />',
        "</p>",
        "",
        '<p align="center">',
        f'  <img src="https://img.shields.io/badge/POTD_Archived-{total}-0ea5e9?style=for-the-badge" alt="Total Archived" />',
        f'  <img src="https://img.shields.io/badge/Easy-{easy}-10b981?style=for-the-badge" alt="Easy" />',
        f'  <img src="https://img.shields.io/badge/Medium-{medium}-f59e0b?style=for-the-badge" alt="Medium" />',
        f'  <img src="https://img.shields.io/badge/Hard-{hard}-ef4444?style=for-the-badge" alt="Hard" />',
        f'  <img src="https://img.shields.io/badge/Topics-{topic_count}-8b5cf6?style=for-the-badge" alt="Topics" />',
        '  <img src="https://img.shields.io/badge/Python-3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />',
        "</p>",
        "",
        '<p align="center">',
        '  <a href="https://leetcode.com/u/aps4934g/"><img src="https://img.shields.io/badge/LeetCode-aps4934g-FFA116?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode Profile" /></a>',
        '  <a href="https://github.com/aps4934"><img src="https://img.shields.io/badge/GitHub-aps4934-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub Profile" /></a>',
        '  <a href="https://portfolio-3hns.onrender.com/"><img src="https://img.shields.io/badge/Portfolio-Visit_Site-0ea5e9?style=flat-square&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>',
        '  <a href="https://github.com/aps4934/potd/commits/main"><img src="https://img.shields.io/github/last-commit/aps4934/potd?style=flat-square&color=10b981" alt="Last Commit" /></a>',
        "</p>",
        "",
        "---",
        "",
        "## About This Repository",
        "",
        "**`potd`** is an automated, visual-first archive of **LeetCode Problems of the Day (POTD)** designed for deep understanding, fast revision, and interview preparation.",
        "",
        "Every single daily challenge is stored in **two places** automatically:",
        "",
        "| Feature | Details |",
        "| :--- | :--- |",
        "| **Date Archive** | Chronological log under [`daily_problems/YYYY-MM-DD/`](daily_problems/) with `metadata.json`, `README.md`, `solution.py`, and `assets/` |",
        "| **Topic Archive** | Mirrored into every matching data structure & algorithm folder under [`topics/`](topics/) (`<topic-slug>/<id>-<title-slug>/`) |",
        "| **Minimum 3 Approaches** | Each `solution.py` progresses from **Brute Force / Baseline → Better / Memoized → Optimal** with complexity docstrings and runnable tests |",
        "| **Visual Explanations** | Rich `README.md` guides with **3D renders / isometric SVGs**, **Mermaid flowcharts**, dry-run trace tables, callouts, and edge-case proofs |",
        "| **Daily Automation** | Syncs automatically every morning at **6:00 AM IST** (right after LeetCode resets at 5:30 AM IST) |",
        "",
        "### Daily Sync Pipeline",
        "",
        "```mermaid",
        "flowchart LR",
        '    A["LeetCode GraphQL"] --> B["fetch_potd.py"]',
        '    B --> C["3+ Python Solutions\\n+ Unit Tests"]',
        '    C --> D["3D / SVG Visuals\\n+ Mermaid README"]',
        '    D --> E["Dual Storage\\nDate + Topic Folders"]',
        '    E --> F["update_readme.py\\n+ Push to GitHub"]',
        "```",
        "",
        "---",
        "",
        "## Progress Snapshot",
        "",
        "| Total Solved | 🟢 Easy | 🟡 Medium | 🔴 Hard | Topics Tracked |",
        "| :---: | :---: | :---: | :---: | :---: |",
        f"| **{total}** | **{easy}** | **{medium}** | **{hard}** | **{topic_count}** |",
        "",
        "---",
        "",
        "## Daily Problems Log",
        "",
    ]

    if entries:
        lines.extend([
            "| Date | # | Problem | Difficulty | Topics | By Date | By Topic |",
            "| :---: | :---: | :--- | :---: | :--- | :---: | :--- |",
        ])
        for e in entries:
            date = e["date"]
            qid = e["question_id"]
            title = e["title"]
            slug = e["title_slug"]
            url = e["url"]
            diff = DIFF_BADGE.get(e["difficulty"], e["difficulty"])
            topic_names = ", ".join(t["name"] for t in e.get("topics", []))
            topic_links = ", ".join(
                f"[`{t['slug']}`](topics/{t['slug']}/{qid}-{slug}/)"
                for t in e.get("topics", [])
            )
            lines.append(
                f"| `{date}` | **{qid}** | [{title}]({url}) | {diff} | {topic_names} | [Open](daily_problems/{date}/) | {topic_links} |"
            )
    else:
        lines.append("_No problems archived yet._")

    lines.extend([
        "",
        "---",
        "",
        "## Topics & Data Structures Index",
        "",
        f"Browse all **{topic_count}** topic folders (new tags are created automatically whenever LeetCode introduces them):",
        "",
    ])
    lines.extend(build_topics_grid(topics, cols=3))

    lines.extend([
        "",
        "---",
        "",
        "## Creator",
        "",
        "<table>",
        "  <tr>",
        '    <td width="110" align="center">',
        '      <img src="https://github.com/aps4934.png?size=100" width="90" height="90" alt="Aditya Pratap Singh" />',
        "    </td>",
        "    <td>",
        "      <strong>Aditya Pratap Singh</strong> &nbsp;•&nbsp; 📍 Kanpur<br/>",
        "      Building consistent daily problem-solving habits with clean multi-approach solutions and visual DSA notes.<br/><br/>",
        '      <a href="https://leetcode.com/u/aps4934g/"><img src="https://img.shields.io/badge/LeetCode-aps4934g-FFA116?style=for-the-badge&logo=leetcode&logoColor=white" alt="LeetCode" /></a>&nbsp;',
        '      <a href="https://github.com/aps4934"><img src="https://img.shields.io/badge/GitHub-@aps4934-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>&nbsp;',
        '      <a href="https://portfolio-3hns.onrender.com/"><img src="https://img.shields.io/badge/Portfolio-Live-0ea5e9?style=for-the-badge" alt="Portfolio" /></a>',
        "    </td>",
        "  </tr>",
        "</table>",
        "",
        "---",
        "",
        "<details>",
        "<summary><b>Repository Structure (click to expand)</b></summary>",
        "",
        "```text",
        "potd/",
        "├── assets/",
        "│   └── banner_3d.svg          # 3D-styled vector hero banner",
        "├── daily_problems/",
        "│   └── YYYY-MM-DD/",
        "│       ├── assets/            # 3D renders / isometric SVGs",
        "│       ├── metadata.json      # Problem metadata used to rebuild this index",
        "│       ├── README.md          # Visual explanation, Mermaid diagrams & dry run",
        "│       └── solution.py        # 3+ approaches + runnable unit tests",
        "├── topics/",
        "│   └── <topic-slug>/",
        "│       └── <id>-<title-slug>/",
        "│           ├── assets/        # Mirrored visuals (self-contained)",
        "│           ├── README.md      # Visual explanation + cross-links",
        "│           └── solution.py    # 3+ approaches + runnable unit tests",
        "├── scripts/",
        "│   ├── fetch_potd.py          # Fetches daily challenge via LeetCode GraphQL",
        "│   └── update_readme.py       # Rebuilds this showcase README automatically",
        "└── README.md",
        "```",
        "",
        "</details>",
        "",
        "---",
        "",
        '<p align="center">',
        '  <sub>Personal learning & revision archive • Problems belong to <a href="https://leetcode.com">LeetCode</a> • Updated automatically via daily workflow</sub>',
        "</p>",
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
