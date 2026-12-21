#!/usr/bin/env python3
"""Rebuild the root README.md for aps4934/potd (topic-wise solved counts only)."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOPICS_DIR = ROOT / "topics"
STATS_PATH = ROOT / "leetcode_stats.json"
README_PATH = ROOT / "README.md"


def count_archived(folder: Path) -> int:
    if not folder.is_dir():
        return 0
    return sum(1 for p in folder.iterdir() if p.is_dir() and (p / "solution.py").is_file())


def build_topic_table(topic_counts: list[dict], cols: int = 2) -> list[str]:
    header = "| " + " | ".join(["Topic | Solved (LC) | Archived"] * cols) + " |"
    sep = "| " + " | ".join([":--- | :---: | :---:"] * cols) + " |"
    rows = [header, sep]
    cells = []
    for t in topic_counts:
        slug = t["slug"]
        name = t["name"]
        solved = t["solved"]
        folder = TOPICS_DIR / slug
        arch = count_archived(folder)
        label = f"[**{name}**](topics/{slug}/)" if folder.is_dir() else f"**{name}**"
        cells.append(f"{label} | `{solved}` | `{arch}`")
    for i in range(0, len(cells), cols):
        chunk = cells[i : i + cols]
        while len(chunk) < cols:
            chunk.append(" | | ")
        rows.append("| " + " | ".join(chunk) + " |")
    return rows


def build_readme() -> str:
    s = json.loads(STATS_PATH.read_text(encoding="utf-8"))
    topic_counts = s.get("topic_counts", [])
    total = s["solved_total"]
    easy = s["solved_easy"]
    medium = s["solved_medium"]
    hard = s["solved_hard"]
    rank = s["ranking"]
    badges = s["badges_count"]

    lines = [
        '<p align="center">',
        '  <img src="assets/banner_3d.svg" alt="LeetCode POTD — Daily Challenges, 3+ Python Approaches, 3D Visual Explanations" width="100%" />',
        "</p>",
        "",
        '<p align="center">',
        f'  <img src="https://img.shields.io/badge/Rank-%23{rank:,}-0ea5e9?style=for-the-badge" alt="Global Rank" />',
        f'  <img src="https://img.shields.io/badge/Solved-{total:,}-38bdf8?style=for-the-badge" alt="Total Solved" />',
        f'  <img src="https://img.shields.io/badge/Easy-{easy}-10b981?style=for-the-badge" alt="Easy" />',
        f'  <img src="https://img.shields.io/badge/Medium-{medium}-f59e0b?style=for-the-badge" alt="Medium" />',
        f'  <img src="https://img.shields.io/badge/Hard-{hard}-ef4444?style=for-the-badge" alt="Hard" />',
        f'  <img src="https://img.shields.io/badge/Badges-{badges}-8b5cf6?style=for-the-badge" alt="Badges" />',
        "</p>",
        "",
        '<p align="center">',
        '  <a href="https://leetcode.com/u/aps4934g/"><img src="https://img.shields.io/badge/LeetCode-aps4934g-FFA116?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode Profile" /></a>',
        '  <a href="https://github.com/aps4934"><img src="https://img.shields.io/badge/GitHub-aps4934-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub Profile" /></a>',
        '  <a href="https://github.com/aps4934/dsa"><img src="https://img.shields.io/badge/Companion-DSA_Roadmap_(C11)-64748b?style=flat-square&logo=c&logoColor=white" alt="DSA Repo" /></a>',
        '  <a href="https://portfolio-3hns.onrender.com/"><img src="https://img.shields.io/badge/Portfolio-Visit_Site-0ea5e9?style=flat-square" alt="Portfolio" /></a>',
        "</p>",
        "",
        "---",
        "",
        "## About This Repository",
        "",
        "**`potd`** is an automated, visual-first archive of **LeetCode Problems of the Day (POTD)** and solved problem tracking:",
        "",
        "| Feature | Location |",
        "| :--- | :--- |",
        "| **Daily Challenges (by Date)** | [`daily_problems/`](daily_problems/) — chronological archive with 3+ Python approaches & 3D/SVG notes |",
        "| **Topic-Wise Solutions** | [`topics/`](topics/) — solutions mirrored into each matching data structure / algorithm folder |",
        f"| **Complete Solved Dataset ({total:,})** | [`solved_archive/all_solved.csv`](solved_archive/all_solved.csv) — full CSV export *(kept out of README for readability)* |",
        "| **Daily Sync Automation** | Runs every morning at **6:00 AM IST** alongside [`aps4934/dsa`](https://github.com/aps4934/dsa) |",
        "",
        "---",
        "",
        "## Overall Solved Summary",
        "",
        "| Global Rank | Total Solved | 🟢 Easy | 🟡 Medium | 🔴 Hard | Topics Covered | Badges |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        f"| **#{rank:,}** | **{total:,}** | **{easy}** | **{medium}** | **{hard}** | **{len(topic_counts)}** | **{badges}** |",
        "",
        "---",
        "",
        f"## Topics & Problems Solved ({len(topic_counts)} Topics)",
        "",
        "> <sub>**Solved (LC)** comes from all **1,156** problems in [`solved_archive/all_solved.csv`](solved_archive/all_solved.csv). **Archived** counts problems currently saved in that folder with 3 unique tested Python solutions + 3D visual diagram.</sub>",
        "",
    ]

    lines.extend(build_topic_table(topic_counts, cols=2))

    lines.extend([
        "",
        "---",
        "",
        "## Daily Sync Pipeline",
        "",
        "```mermaid",
        "flowchart LR",
        '    A["LeetCode GraphQL"] --> B["fetch_potd.py"]',
        '    B --> C["3+ Python Solutions\\n+ Unit Tests"]',
        '    C --> D["3D / SVG Visuals\\n+ Mermaid README"]',
        '    D --> E["Dual Storage\\ndaily_problems/ + topics/"]',
        '    E --> F["Push to GitHub\\n+ Sync aps4934/dsa"]',
        "```",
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
        '<p align="center">',
        '  <sub>Personal learning & revision archive • Problems belong to <a href="https://leetcode.com">LeetCode</a> • Updated automatically daily</sub>',
        "</p>",
        "",
    ])
    return "\n".join(lines)


def main() -> None:
    README_PATH.write_text(build_readme(), encoding="utf-8")
    s = json.loads(STATS_PATH.read_text(encoding="utf-8"))
    print(f"Updated {README_PATH} ({s['solved_total']} solved, {len(s.get('topic_counts', []))} topics)")


if __name__ == "__main__":
    main()
