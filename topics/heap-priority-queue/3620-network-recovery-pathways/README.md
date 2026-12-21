# 3620. Network Recovery Pathways

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--07--03-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Network Recovery Pathways](https://leetcode.com/problems/network-recovery-pathways/)
- **Topics:** Array, Binary Search, Dynamic Programming, Graph, Topological Sort, Heap (Priority Queue), Shortest Path
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/3620-network-recovery-pathways/`](../../array/3620-network-recovery-pathways/)
  - [`topics/binary-search/3620-network-recovery-pathways/`](../../binary-search/3620-network-recovery-pathways/)
  - [`topics/dynamic-programming/3620-network-recovery-pathways/`](../../dynamic-programming/3620-network-recovery-pathways/)
  - [`topics/graph/3620-network-recovery-pathways/`](../../graph/3620-network-recovery-pathways/)
  - [`topics/topological-sort/3620-network-recovery-pathways/`](../../topological-sort/3620-network-recovery-pathways/)
  - [`topics/heap-priority-queue/3620-network-recovery-pathways/`](../../heap-priority-queue/3620-network-recovery-pathways/)
  - [`topics/shortest-path/3620-network-recovery-pathways/`](../../shortest-path/3620-network-recovery-pathways/)

<p align="center">
  <img src="assets/lc3620_3d.svg" alt="3D visual solution for #3620 Network Recovery Pathways" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

In a DAG where some nodes may be offline, find the maximum possible minimum-edge cost on a path from `0` to `n-1` with total cost `<= k`.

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

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
