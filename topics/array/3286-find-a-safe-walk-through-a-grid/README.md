# 3286. Find a Safe Walk Through a Grid

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--07--02-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Find a Safe Walk Through a Grid](https://leetcode.com/problems/find-a-safe-walk-through-a-grid/)
- **Topics:** Array, Breadth-First Search, Graph, Heap (Priority Queue), Matrix, Shortest Path
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/3286-find-a-safe-walk-through-a-grid/`](../../array/3286-find-a-safe-walk-through-a-grid/)
  - [`topics/breadth-first-search/3286-find-a-safe-walk-through-a-grid/`](../../breadth-first-search/3286-find-a-safe-walk-through-a-grid/)
  - [`topics/graph/3286-find-a-safe-walk-through-a-grid/`](../../graph/3286-find-a-safe-walk-through-a-grid/)
  - [`topics/heap-priority-queue/3286-find-a-safe-walk-through-a-grid/`](../../heap-priority-queue/3286-find-a-safe-walk-through-a-grid/)
  - [`topics/matrix/3286-find-a-safe-walk-through-a-grid/`](../../matrix/3286-find-a-safe-walk-through-a-grid/)
  - [`topics/shortest-path/3286-find-a-safe-walk-through-a-grid/`](../../shortest-path/3286-find-a-safe-walk-through-a-grid/)

<p align="center">
  <img src="assets/lc3286_3d.svg" alt="3D visual solution for #3286 Find a Safe Walk Through a Grid" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Find the minimum-damage path from `(0, 0)` to `(m-1, n-1)` in a `0/1` grid using **0-1 BFS** and check `minDamage < health`.

---

## Pseudocode

```text
FUNCTION findSafeWalk(grid, health):
  dist[r][c] = INF; dist[0][0] = grid[0][0]
  deque = [(0, 0)]
  WHILE deque not empty:
    (r, c) = deque.popFront()
    FOR neighbor (nr, nc):
      nd = dist[r][c] + grid[nr][nc]
      IF nd < dist[nr][nc]:
        dist[nr][nc] = nd
        IF grid[nr][nc] == 0: deque.pushFront((nr, nc))
        ELSE: deque.pushBack((nr, nc))
  RETURN (dist[m-1][n-1] < health)
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Dijkstra | `O(mn log(mn))` | `O(mn)` |
| 2. Best-health BFS | `O(mn · H)` worst | `O(mn)` |
| 3. 0-1 BFS (deque) | **`O(mn)`** | `O(mn)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
