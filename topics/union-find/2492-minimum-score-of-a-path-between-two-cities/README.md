# 2492. Minimum Score of a Path Between Two Cities

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--07--04-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Minimum Score of a Path Between Two Cities](https://leetcode.com/problems/minimum-score-of-a-path-between-two-cities/)
- **Topics:** Depth-First Search, Breadth-First Search, Union Find, Graph
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/depth-first-search/2492-minimum-score-of-a-path-between-two-cities/`](../../depth-first-search/2492-minimum-score-of-a-path-between-two-cities/)
  - [`topics/breadth-first-search/2492-minimum-score-of-a-path-between-two-cities/`](../../breadth-first-search/2492-minimum-score-of-a-path-between-two-cities/)
  - [`topics/union-find/2492-minimum-score-of-a-path-between-two-cities/`](../../union-find/2492-minimum-score-of-a-path-between-two-cities/)
  - [`topics/graph/2492-minimum-score-of-a-path-between-two-cities/`](../../graph/2492-minimum-score-of-a-path-between-two-cities/)

<p align="center">
  <img src="assets/lc2492_3d.svg" alt="3D visual solution for #2492 Minimum Score of a Path Between Two Cities" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Because walks may revisit nodes/edges, the minimum score on any path from city `1` to city `n` is simply the minimum edge weight inside city `1`'s connected component.

---

## Pseudocode

```text
FUNCTION minScore(n, roads):
  Build adjacency list / DSU from roads
  Traverse component containing node 1 (BFS / DFS / DSU)
  RETURN min edge weight w for every edge (u, v, w) connected to 1
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Iterative DFS | `O(V + E)` | `O(V + E)` |
| 2. BFS | `O(V + E)` | `O(V + E)` |
| 3. Union-Find (DSU) | `O((V + E) α(V))` | `O(V)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
