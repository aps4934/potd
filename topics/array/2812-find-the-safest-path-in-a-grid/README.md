# 2812. Find the Safest Path in a Grid

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%232812-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc2812_3d.svg" alt="3D visual solution for #2812 Find the Safest Path in a Grid" width="100%" />
</p>

- **LeetCode Link:** [Find the Safest Path in a Grid](https://leetcode.com/problems/find-the-safest-path-in-a-grid/)
- **Topics:** Array, Binary Search, Breadth-First Search, Union Find, Heap (Priority Queue), Matrix
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Decouple into 2 phases: (1) distance to nearest thief via multi-source BFS, (2) maximize bottleneck distance along a path.

### How the Optimal Approach Works
Enqueue ALL thieves simultaneously at `dist=0` to compute Manhattan safeness. Then maximize minimum cell safeness via Max-Heap Dijkstra, Binary Search + BFS, or descending Union-Find!

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `maximumSafenessFactor_bsearch()`
- Approach 1: Multi-source BFS + Binary Search + BFS. Time O(n^2 log n), Space O(n^2).

### Approach 2 — `maximumSafenessFactor_dsu()`
- Approach 2: Multi-source BFS + Union-Find descending safeness. Time O(n^2 α(n^2)), Space O(n^2).

### Approach 3 — `maximumSafenessFactor()` ⭐ Optimal
- Approach 3: Multi-source BFS + Max-Heap Dijkstra. Time O(n^2 log n), Space O(n^2).

---

## Pseudocode

```text
FUNCTION maximumSafenessFactor(grid):
  1. Multi-source BFS from all thieves (1s) -> safeness[r][c]
  2. Max-heap Dijkstra (or Binary Search + BFS) from (0,0) to (n-1,n-1):
       maximize min(safeness) along the path
```

---

## Dry Run Example

> [!TIP]
> `[[0,0,1],[0,0,0],[0,0,0]]` → safeness corner-to-corner bottleneck is `2`.

---

## Edge Cases & Pitfalls

Start or end cell holds a thief (`dist==0`) → immediately returns `0`.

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
