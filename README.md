<p align="center">
  <img src="assets/banner_3d.svg" alt="LeetCode POTD — Daily Challenges, 3+ Python Approaches, 3D Visual Explanations" width="100%" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/POTD_Archived-1-0ea5e9?style=for-the-badge" alt="Total Archived" />
  <img src="https://img.shields.io/badge/Easy-0-10b981?style=for-the-badge" alt="Easy" />
  <img src="https://img.shields.io/badge/Medium-0-f59e0b?style=for-the-badge" alt="Medium" />
  <img src="https://img.shields.io/badge/Hard-1-ef4444?style=for-the-badge" alt="Hard" />
  <img src="https://img.shields.io/badge/Topics-30-8b5cf6?style=for-the-badge" alt="Topics" />
  <img src="https://img.shields.io/badge/Python-3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
</p>

<p align="center">
  <a href="https://leetcode.com/u/aps4934g/"><img src="https://img.shields.io/badge/LeetCode-aps4934g-FFA116?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode Profile" /></a>
  <a href="https://github.com/aps4934"><img src="https://img.shields.io/badge/GitHub-aps4934-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub Profile" /></a>
  <a href="https://portfolio-3hns.onrender.com/"><img src="https://img.shields.io/badge/Portfolio-Visit_Site-0ea5e9?style=flat-square&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
  <a href="https://github.com/aps4934/potd/commits/main"><img src="https://img.shields.io/github/last-commit/aps4934/potd?style=flat-square&color=10b981" alt="Last Commit" /></a>
</p>

---

## About This Repository

**`potd`** is an automated, visual-first archive of **LeetCode Problems of the Day (POTD)** designed for deep understanding, fast revision, and interview preparation.

Every single daily challenge is stored in **two places** automatically:

| Feature | Details |
| :--- | :--- |
| **Date Archive** | Chronological log under [`daily_problems/YYYY-MM-DD/`](daily_problems/) with `metadata.json`, `README.md`, `solution.py`, and `assets/` |
| **Topic Archive** | Mirrored into every matching data structure & algorithm folder under [`topics/`](topics/) (`<topic-slug>/<id>-<title-slug>/`) |
| **Minimum 3 Approaches** | Each `solution.py` progresses from **Brute Force / Baseline → Better / Memoized → Optimal** with complexity docstrings and runnable tests |
| **Visual Explanations** | Rich `README.md` guides with **3D renders / isometric SVGs**, **Mermaid flowcharts**, dry-run trace tables, callouts, and edge-case proofs |
| **Daily Automation** | Syncs automatically every morning at **6:00 AM IST** (right after LeetCode resets at 5:30 AM IST) |

### Daily Sync Pipeline

```mermaid
flowchart LR
    A["LeetCode GraphQL"] --> B["fetch_potd.py"]
    B --> C["3+ Python Solutions\n+ Unit Tests"]
    C --> D["3D / SVG Visuals\n+ Mermaid README"]
    D --> E["Dual Storage\nDate + Topic Folders"]
    E --> F["update_readme.py\n+ Push to GitHub"]
```

---

## Progress Snapshot

| Total Solved | 🟢 Easy | 🟡 Medium | 🔴 Hard | Topics Tracked |
| :---: | :---: | :---: | :---: | :---: |
| **1** | **0** | **0** | **1** | **30** |

---

## Daily Problems Log

| Date | # | Problem | Difficulty | Topics | By Date | By Topic |
| :---: | :---: | :--- | :---: | :--- | :---: | :--- |
| `2026-12-21` | **2060** | [Check if an Original String Exists Given Two Encoded Strings](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/) | 🔴 Hard | String, Dynamic Programming | [Open](daily_problems/2026-12-21/) | [`string`](topics/string/2060-check-if-an-original-string-exists-given-two-encoded-strings/), [`dynamic-programming`](topics/dynamic-programming/2060-check-if-an-original-string-exists-given-two-encoded-strings/) |

---

## Topics & Data Structures Index

Browse all **30** topic folders (new tags are created automatically whenever LeetCode introduces them):

| Topic (Count) | Topic (Count) | Topic (Count) |
| :--- | :--- | :--- |
| [**Array**](topics/array/) `0` | [**Backtracking**](topics/backtracking/) `0` | [**Binary Search**](topics/binary-search/) `0` |
| [**Binary Search Tree**](topics/binary-search-tree/) `0` | [**Binary Tree**](topics/binary-tree/) `0` | [**Bit Manipulation**](topics/bit-manipulation/) `0` |
| [**Breadth First Search**](topics/breadth-first-search/) `0` | [**Depth First Search**](topics/depth-first-search/) `0` | [**Divide And Conquer**](topics/divide-and-conquer/) `0` |
| [**Dynamic Programming**](topics/dynamic-programming/) `1` | [**Graph**](topics/graph/) `0` | [**Greedy**](topics/greedy/) `0` |
| [**Hash Table**](topics/hash-table/) `0` | [**Heap Priority Queue**](topics/heap-priority-queue/) `0` | [**Intervals**](topics/intervals/) `0` |
| [**Linked List**](topics/linked-list/) `0` | [**Math**](topics/math/) `0` | [**Matrix**](topics/matrix/) `0` |
| [**Monotonic Stack**](topics/monotonic-stack/) `0` | [**Prefix Sum**](topics/prefix-sum/) `0` | [**Queue**](topics/queue/) `0` |
| [**Recursion**](topics/recursion/) `0` | [**Sliding Window**](topics/sliding-window/) `0` | [**Sorting**](topics/sorting/) `0` |
| [**Stack**](topics/stack/) `0` | [**String**](topics/string/) `1` | [**Tree**](topics/tree/) `0` |
| [**Trie**](topics/trie/) `0` | [**Two Pointers**](topics/two-pointers/) `0` | [**Union Find**](topics/union-find/) `0` |

---

## Creator

<table>
  <tr>
    <td width="110" align="center">
      <img src="https://github.com/aps4934.png?size=100" width="90" height="90" alt="Aditya Pratap Singh" />
    </td>
    <td>
      <strong>Aditya Pratap Singh</strong> &nbsp;•&nbsp; 📍 Kanpur<br/>
      Building consistent daily problem-solving habits with clean multi-approach solutions and visual DSA notes.<br/><br/>
      <a href="https://leetcode.com/u/aps4934g/"><img src="https://img.shields.io/badge/LeetCode-aps4934g-FFA116?style=for-the-badge&logo=leetcode&logoColor=white" alt="LeetCode" /></a>&nbsp;
      <a href="https://github.com/aps4934"><img src="https://img.shields.io/badge/GitHub-@aps4934-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>&nbsp;
      <a href="https://portfolio-3hns.onrender.com/"><img src="https://img.shields.io/badge/Portfolio-Live-0ea5e9?style=for-the-badge" alt="Portfolio" /></a>
    </td>
  </tr>
</table>

---

<details>
<summary><b>Repository Structure (click to expand)</b></summary>

```text
potd/
├── assets/
│   └── banner_3d.svg          # 3D-styled vector hero banner
├── daily_problems/
│   └── YYYY-MM-DD/
│       ├── assets/            # 3D renders / isometric SVGs
│       ├── metadata.json      # Problem metadata used to rebuild this index
│       ├── README.md          # Visual explanation, Mermaid diagrams & dry run
│       └── solution.py        # 3+ approaches + runnable unit tests
├── topics/
│   └── <topic-slug>/
│       └── <id>-<title-slug>/
│           ├── assets/        # Mirrored visuals (self-contained)
│           ├── README.md      # Visual explanation + cross-links
│           └── solution.py    # 3+ approaches + runnable unit tests
├── scripts/
│   ├── fetch_potd.py          # Fetches daily challenge via LeetCode GraphQL
│   └── update_readme.py       # Rebuilds this showcase README automatically
└── README.md
```

</details>

---

<p align="center">
  <sub>Personal learning & revision archive • Problems belong to <a href="https://leetcode.com">LeetCode</a> • Updated automatically via daily workflow</sub>
</p>
