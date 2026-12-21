# 2812. Find the Safest Path in a Grid

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--07--01-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Find the Safest Path in a Grid](https://leetcode.com/problems/find-the-safest-path-in-a-grid/)
- **Topics:** Array, Binary Search, Breadth-First Search, Union Find, Heap (Priority Queue), Matrix
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/2812-find-the-safest-path-in-a-grid/`](../../array/2812-find-the-safest-path-in-a-grid/)
  - [`topics/binary-search/2812-find-the-safest-path-in-a-grid/`](../../binary-search/2812-find-the-safest-path-in-a-grid/)
  - [`topics/breadth-first-search/2812-find-the-safest-path-in-a-grid/`](../../breadth-first-search/2812-find-the-safest-path-in-a-grid/)
  - [`topics/union-find/2812-find-the-safest-path-in-a-grid/`](../../union-find/2812-find-the-safest-path-in-a-grid/)
  - [`topics/heap-priority-queue/2812-find-the-safest-path-in-a-grid/`](../../heap-priority-queue/2812-find-the-safest-path-in-a-grid/)
  - [`topics/matrix/2812-find-the-safest-path-in-a-grid/`](../../matrix/2812-find-the-safest-path-in-a-grid/)

<p align="center">
  <img src="assets/lc2812_3d.svg" alt="3D visual solution for #2812 Find the Safest Path in a Grid" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Compute each cell's Manhattan distance to the nearest thief via multi-source BFS, then maximize the minimum distance along a path from `(0, 0)` to `(n-1, n-1)`.

---

## Pseudocode

```text
FUNCTION maximumSafenessFactor(grid):
  1. Multi-source BFS from all thieves (1s) -> safeness[r][c]
  2. Max-heap Dijkstra (or Binary Search + BFS) from (0,0) to (n-1,n-1):
       maximize min(safeness) along the path
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. BFS + Binary Search | `O(n^2 log n)` | `O(n^2)` |
| 2. BFS + Union-Find | `O(n^2 α(n^2))` | `O(n^2)` |
| 3. BFS + Max-Heap Dijkstra | `O(n^2 log n)` | `O(n^2)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
