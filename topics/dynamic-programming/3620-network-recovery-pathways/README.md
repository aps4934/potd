# 3620. Network Recovery Pathways

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%233620-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc3620_3d.svg" alt="3D visual solution for #3620 Network Recovery Pathways" width="100%" />
</p>

- **LeetCode Link:** [Network Recovery Pathways](https://leetcode.com/problems/network-recovery-pathways/)
- **Topics:** Array, Binary Search, Dynamic Programming, Graph, Topological Sort, Heap (Priority Queue), Shortest Path
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Monotonicity of minimum-edge threshold lets us Binary Search `minEdge` and check feasibility with DAG DP in `O(V + E)`!

### How the Optimal Approach Works
Keep only edges where both endpoints are `online` and `w >= thr`. Compute minimum total cost `0 → n-1` via Kahn's Topological DP (or Dijkstra / Memoized DFS) and check `dist[n-1] <= k`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `findMaxPathScore_dijkstra()`
- Approach 1: Binary search + Dijkstra on edges >= mid. Time O((V+E) log V log W), Space O(V+E).

### Approach 2 — `findMaxPathScore_topo()`
- Approach 2: Binary search + DAG DP in topological order. Time O((V+E) log W), Space O(V+E).

### Approach 3 — `findMaxPathScore()` ⭐ Optimal
- Approach 3: Descending edge-threshold Binary Search + Top-Down Memoized DAG DFS. Time O((V+E) log W), Space O(V+E).

---

## Pseudocode

```text
FUNCTION canAchieve(minEdge):
  Keep only edges (u, v, w) where online[u], online[v], and w >= minEdge
  Run Dijkstra (or DAG DP in topological order) for min total cost 0 -> n-1
  RETURN (dist[n-1] <= k)

FUNCTION findMaxPathScore(edges, online, k):
  Binary search over sorted distinct edge weights -> largest feasible minEdge
```

---

## Dry Run Example

> [!TIP]
> `edges=[[0,1,5],[1,3,10],[0,2,3],[2,3,4]], k=10` → path `0→2→3` costs `7 ≤ 10`, min edge `3` → `3`.

---

## Edge Cases & Pitfalls

Offline intermediate nodes must be excluded; return `-1` if no feasible path exists.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Binary Search + Dijkstra | `O((V+E) log V log W)` | `O(V + E)` |
| 2. Binary Search + DAG DP | `O((V+E) log W)` | `O(V + E)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
