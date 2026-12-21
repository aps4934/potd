#!/usr/bin/env python3
"""Rebuild the root README.md showcase for aps4934/potd."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAILY_DIR = ROOT / "daily_problems"
RECENT_DIR = ROOT / "solved_recent"
TOPICS_DIR = ROOT / "topics"
STATS_PATH = ROOT / "leetcode_stats.json"
README_PATH = ROOT / "README.md"

DIFF_BADGE = {"Easy": "🟢 Easy", "Medium": "🟡 Medium", "Hard": "🔴 Hard"}


def topic_title(slug: str) -> str:
    return " ".join(part.capitalize() for part in slug.split("-"))


def load_entries(folder: Path) -> list[dict]:
    entries = []
    if not folder.exists():
        return entries
    for meta_path in sorted(folder.glob("*/metadata.json"), reverse=True):
        with meta_path.open("r", encoding="utf-8") as f:
            entries.append(json.load(f))
    entries.sort(key=lambda e: (e["date"], int(e["question_id"])), reverse=True)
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
    cells = [f"[**{topic_title(slug)}**](topics/{slug}/) `{count}`" for slug, count in topics]
    for i in range(0, len(cells), cols):
        chunk = cells[i : i + cols]
        while len(chunk) < cols:
            chunk.append("")
        rows.append("| " + " | ".join(chunk) + " |")
    return rows


def build_stats_block() -> list[str]:
    if not STATS_PATH.exists():
        return []
    s = json.loads(STATS_PATH.read_text(encoding="utf-8"))
    top = s.get("top_topics", [])[:12]
    topic_chips = " · ".join(f"**{t['name']}** `{t['solved']}`" for t in top)
    return [
        "---",
        "",
        "## Live LeetCode Profile Stats (`@aps4934g`)",
        "",
        "| Global Rank | Total Solved | 🟢 Easy | 🟡 Medium | 🔴 Hard | Badges |",
        "| :---: | :---: | :---: | :---: | :---: | :---: |",
        f"| **#{s['ranking']:,}** | **{s['solved_total']:,}** | **{s['solved_easy']}** | **{s['solved_medium']}** | **{s['solved_hard']}** | **{s['badges_count']}** |",
        "",
        f"**Top Topics:** {topic_chips}",
        "",
        "> <sub>Note: LeetCode caps the public `recentAcSubmissionList` feed at 20 problems and keeps older solved lists/source code private. All 20 visible recent problems are archived below with freshly written, verified 3-approach reference solutions.</sub>",
        "",
    ]


def build_readme() -> str:
    daily = load_entries(DAILY_DIR)
    recent = load_entries(RECENT_DIR)
    topics = collect_topics()

    combined = {e["question_id"]: e for e in daily + recent}
    total = len(combined)
    easy = sum(1 for e in combined.values() if e.get("difficulty") == "Easy")
    medium = sum(1 for e in combined.values() if e.get("difficulty") == "Medium")
    hard = sum(1 for e in combined.values() if e.get("difficulty") == "Hard")
    topic_count = len(topics)

    lines = [
        '<p align="center">',
        '  <img src="assets/banner_3d.svg" alt="LeetCode POTD — Daily Challenges, 3+ Python Approaches, 3D Visual Explanations" width="100%" />',
        "</p>",
        "",
        '<p align="center">',
        f'  <img src="https://img.shields.io/badge/Archived-{total}-0ea5e9?style=for-the-badge" alt="Total Archived" />',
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
        '  <a href="https://github.com/aps4934/dsa"><img src="https://img.shields.io/badge/Companion-DSA_Roadmap_(C11)-64748b?style=flat-square&logo=c&logoColor=white" alt="DSA Repo" /></a>',
        '  <a href="https://portfolio-3hns.onrender.com/"><img src="https://img.shields.io/badge/Portfolio-Visit_Site-0ea5e9?style=flat-square" alt="Portfolio" /></a>',
        "</p>",
        "",
        "---",
        "",
        "## About This Repository",
        "",
        "**`potd`** is an automated, visual-first archive of **LeetCode Problems of the Day (POTD)** and **recent accepted solutions** designed for deep understanding, fast revision, and interview preparation.",
        "",
        "| Feature | Details |",
        "| :--- | :--- |",
        "| **Date Archive** | Chronological POTD log under [`daily_problems/YYYY-MM-DD/`](daily_problems/) with `metadata.json`, `README.md`, `solution.py`, and `assets/` |",
        "| **Topic Archive** | Organized into every matching data structure & algorithm folder under [`topics/`](topics/) (`<topic-slug>/<id>-<title-slug>/`) |",
        "| **Minimum 3 Approaches** | Each `solution.py` progresses from **Brute Force / Baseline → Better → Optimal** with complexity docstrings and runnable tests |",
        "| **Visual Explanations** | Rich `README.md` guides with **3D renders / isometric SVGs**, **Mermaid flowcharts**, dry-run trace tables, callouts, and edge-case proofs |",
        "| **Daily Automation** | Syncs automatically every morning at **6:00 AM IST** alongside [`aps4934/dsa`](https://github.com/aps4934/dsa) |",
        "",
    ]
    lines.extend(build_stats_block())

    lines.extend([
        "---",
        "",
        "## Daily Problems Log (POTD)",
        "",
    ])
    if daily:
        lines.extend([
            "| Date | # | Problem | Difficulty | Topics | By Date | By Topic |",
            "| :---: | :---: | :--- | :---: | :--- | :---: | :--- |",
        ])
        for e in daily:
            d, qid, title, slug, url = e["date"], e["question_id"], e["title"], e["title_slug"], e["url"]
            diff = DIFF_BADGE.get(e["difficulty"], e["difficulty"])
            tnames = ", ".join(t["name"] for t in e.get("topics", []))
            tlinks = ", ".join(f"[`{t['slug']}`](topics/{t['slug']}/{qid}-{slug}/)" for t in e.get("topics", []))
            lines.append(f"| `{d}` | **{qid}** | [{title}]({url}) | {diff} | {tnames} | [Open](daily_problems/{d}/) | {tlinks} |")
    else:
        lines.append("_No daily problems archived yet._")

    if recent:
        lines.extend([
            "",
            "---",
            "",
            f"## Recently Solved Archive ({len(recent)} Public Accepted)",
            "",
            "| Accepted | # | Problem | Difficulty | Topics | Solution |",
            "| :---: | :---: | :--- | :---: | :--- | :---: |",
        ])
        for e in recent:
            d, qid, title, slug, url = e["date"], e["question_id"], e["title"], e["title_slug"], e["url"]
            diff = DIFF_BADGE.get(e["difficulty"], e["difficulty"])
            tnames = ", ".join(t["name"] for t in e.get("topics", [])[:3])
            first_slug = e["topics"][0]["slug"]
            lines.append(f"| `{d}` | **{qid}** | [{title}]({url}) | {diff} | {tnames} | [Open](topics/{first_slug}/{qid}-{slug}/) |")

    lines.extend([
        "",
        "---",
        "",
        "## Topics & Data Structures Index",
        "",
        f"Browse all **{topic_count}** topic folders:",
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
        '<p align="center">',
        '  <sub>Personal learning & revision archive • Problems belong to <a href="https://leetcode.com">LeetCode</a> • Updated automatically daily</sub>',
        "</p>",
        "",
    ])
    return "\n".join(lines)


def main() -> None:
    README_PATH.write_text(build_readme(), encoding="utf-8")
    print(f"Updated {README_PATH} ({len(load_entries(DAILY_DIR))} daily, {len(load_entries(RECENT_DIR))} recent, {len(collect_topics())} topics)")


if __name__ == "__main__":
    main()
