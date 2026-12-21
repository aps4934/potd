# 3286. Find a Safe Walk Through a Grid

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%233286-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc3286_3d.svg" alt="3D visual solution for #3286 Find a Safe Walk Through a Grid" width="100%" />
</p>

- **LeetCode Link:** [Find a Safe Walk Through a Grid](https://leetcode.com/problems/find-a-safe-walk-through-a-grid/)
- **Topics:** Array, Breadth-First Search, Graph, Heap (Priority Queue), Matrix, Shortest Path
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Every cell costs `0` (safe) or `1` (unsafe) health — classic **0-1 BFS** computes exact minimum damage in `O(m · n)`!

### How the Optimal Approach Works
Push `0`-cost neighbors to the **front** of a deque and `1`-cost neighbors to the **back**. Return `True` iff `dist[m-1][n-1] < health` (must stay strictly positive `>= 1`).

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `findSafeWalk_dijkstra()`
- Approach 1: Dijkstra shortest damage path. Time O(mn log(mn)), Space O(mn).

### Approach 2 — `findSafeWalk_bfs_states()`
- Approach 2: Standard BFS tracking best remaining health. Time O(mn · H) worst, Space O(mn).

### Approach 3 — `findSafeWalk()` ⭐ Optimal
- Approach 3: Optimal 0-1 BFS using a deque. Time O(mn), Space O(mn).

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

## Dry Run Example

> [!TIP]
> `grid=[[1,1,1],[1,0,1],[1,1,1]]` → min damage is `4` → `health=5` is `True`, `health=4` is `False`.

---

## Edge Cases & Pitfalls

Starting cell `(0, 0)` can itself be `1` — subtract `grid[0][0]` right away!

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
