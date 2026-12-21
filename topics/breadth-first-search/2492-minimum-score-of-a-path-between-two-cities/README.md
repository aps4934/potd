# 2492. Minimum Score of a Path Between Two Cities

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%232492-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc2492_3d.svg" alt="3D visual solution for #2492 Minimum Score of a Path Between Two Cities" width="100%" />
</p>

- **LeetCode Link:** [Minimum Score of a Path Between Two Cities](https://leetcode.com/problems/minimum-score-of-a-path-between-two-cities/)
- **Topics:** Depth-First Search, Breadth-First Search, Union Find, Graph
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Since paths can revisit cities and roads, ANY edge inside city `1`'s connected component can be crossed on the way to city `n`.

### How the Optimal Approach Works
Ignore shortest-path weight accumulation — just explore node `1`'s component (DFS / BFS / DSU) and return the smallest edge weight found!

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `minScore_dfs()`
- Approach 1: Iterative DFS on component of node 1. Time O(V+E), Space O(V+E).

### Approach 2 — `minScore_bfs()`
- Approach 2: BFS on component of node 1. Time O(V+E), Space O(V+E).

### Approach 3 — `minScore()` ⭐ Optimal
- Approach 3: Union-Find (DSU) component check. Time O((V+E) α(V)), Space O(V).

---

## Pseudocode

```text
FUNCTION minScore(n, roads):
  Build adjacency list / DSU from roads
  Traverse component containing node 1 (BFS / DFS / DSU)
  RETURN min edge weight w for every edge (u, v, w) connected to 1
```

---

## Dry Run Example

> [!TIP]
> `n=4, [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]` → min edge in component is `5`.

---

## Edge Cases & Pitfalls

Disconnected components containing even smaller edges (e.g. edge `1` between nodes `4-5`) MUST be ignored!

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
