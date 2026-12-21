# LeetCode Problem of the Day (POTD)

Automated archive of daily LeetCode challenges organized in **two places**:

1. **By Date:** `daily_problems/YYYY-MM-DD/`
2. **By Topic / Data Structure:** `topics/<topic-slug>/<id>-<title-slug>/`

Each problem includes:
- A **detailed explanation** (`README.md`) covering problem statement, intuition, step-by-step walkthrough, dry run, edge cases, and complexity comparison.
- At least **3 distinct Python approaches** (`solution.py`) progressing from baseline/brute-force to optimal, with runnable local tests.

**Total Daily Problems Archived:** 1

---

## Daily Problems Log

| Date | # | Problem | Difficulty | Topics | Daily | Topic Folder(s) |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-21 | 2060 | [Check if an Original String Exists Given Two Encoded Strings](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/) | Hard | String, Dynamic Programming | [Solution](daily_problems/2026-12-21/) | [string](topics/string/2060-check-if-an-original-string-exists-given-two-encoded-strings/), [dynamic-programming](topics/dynamic-programming/2060-check-if-an-original-string-exists-given-two-encoded-strings/) |

---

## Topics / Data Structures Index

| Topic | Problems | Folder |
| --- | --- | --- |
| Array | 0 | [`topics/array/`](topics/array/) |
| Backtracking | 0 | [`topics/backtracking/`](topics/backtracking/) |
| Binary Search | 0 | [`topics/binary-search/`](topics/binary-search/) |
| Binary Search Tree | 0 | [`topics/binary-search-tree/`](topics/binary-search-tree/) |
| Binary Tree | 0 | [`topics/binary-tree/`](topics/binary-tree/) |
| Bit Manipulation | 0 | [`topics/bit-manipulation/`](topics/bit-manipulation/) |
| Breadth First Search | 0 | [`topics/breadth-first-search/`](topics/breadth-first-search/) |
| Depth First Search | 0 | [`topics/depth-first-search/`](topics/depth-first-search/) |
| Divide And Conquer | 0 | [`topics/divide-and-conquer/`](topics/divide-and-conquer/) |
| Dynamic Programming | 1 | [`topics/dynamic-programming/`](topics/dynamic-programming/) |
| Graph | 0 | [`topics/graph/`](topics/graph/) |
| Greedy | 0 | [`topics/greedy/`](topics/greedy/) |
| Hash Table | 0 | [`topics/hash-table/`](topics/hash-table/) |
| Heap Priority Queue | 0 | [`topics/heap-priority-queue/`](topics/heap-priority-queue/) |
| Intervals | 0 | [`topics/intervals/`](topics/intervals/) |
| Linked List | 0 | [`topics/linked-list/`](topics/linked-list/) |
| Math | 0 | [`topics/math/`](topics/math/) |
| Matrix | 0 | [`topics/matrix/`](topics/matrix/) |
| Monotonic Stack | 0 | [`topics/monotonic-stack/`](topics/monotonic-stack/) |
| Prefix Sum | 0 | [`topics/prefix-sum/`](topics/prefix-sum/) |
| Queue | 0 | [`topics/queue/`](topics/queue/) |
| Recursion | 0 | [`topics/recursion/`](topics/recursion/) |
| Sliding Window | 0 | [`topics/sliding-window/`](topics/sliding-window/) |
| Sorting | 0 | [`topics/sorting/`](topics/sorting/) |
| Stack | 0 | [`topics/stack/`](topics/stack/) |
| String | 1 | [`topics/string/`](topics/string/) |
| Tree | 0 | [`topics/tree/`](topics/tree/) |
| Trie | 0 | [`topics/trie/`](topics/trie/) |
| Two Pointers | 0 | [`topics/two-pointers/`](topics/two-pointers/) |
| Union Find | 0 | [`topics/union-find/`](topics/union-find/) |

---

## Repository Structure

```text
potd/
├── daily_problems/
│   └── YYYY-MM-DD/
│       ├── metadata.json
│       ├── README.md          # Detailed explanation & dry run
│       └── solution.py        # 3+ approaches + local tests
├── topics/
│   └── <topic-slug>/
│       └── <id>-<title-slug>/
│           ├── README.md      # Detailed explanation & dry run
│           └── solution.py    # 3+ approaches + local tests
├── scripts/
│   ├── fetch_potd.py          # Fetches daily challenge via LeetCode GraphQL
│   └── update_readme.py       # Rebuilds this root index
└── README.md
```
