# 1791. Find Center of Star Graph

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--31-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-Graph_Theory-8b5cf6?style=for-the-badge" alt="Graph Theory" />
</p>

<p align="center">
  <img src="assets/star_graph_hero_3d.jpg" alt="3D isometric illustration of LeetCode 1791 showing star graph center node 2 connected to leaves 1, 3, and 4 with O(1) intersection of edges[0] and edges[1]" width="100%" />
</p>

- **LeetCode Link:** [1791. Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + 308 common & differential tests + `n = 100,000` stress test)
- **Daily Folder:** [`daily_problems/2026-12-31/`](../../../daily_problems/2026-12-31/)
- **Topic Folder(s):**
  - [`topics/graph/1791-find-center-of-star-graph/`](../../graph/1791-find-center-of-star-graph/)

---

## Problem Statement

There is an undirected **star** graph consisting of `n` nodes labeled from `1` to `n`. A star graph is a graph where there is one **center** node and **exactly** `n - 1` edges that connect the center node with every other node.

You are given a 2D integer array `edges` where each `edges[i] = [ui, vi]` indicates that there is an edge between the nodes `ui` and `vi`. Return the **center** of the given star graph.

> [!NOTE]
> Even though `n` can be as large as `10^5` (meaning `99,999` edges), a valid star graph guarantees that **every edge shares the center node**. Consequently, inspecting just the first two edges `edges[0]` and `edges[1]` determines the center in **`O(1)` time and `O(1)` space**.

### Examples

| # | `edges` | `n` | Center Degree (`n - 1`) | Output |
| :-: | :--- | :-: | :-: | :-: |
| 1 | `[[1, 2], [2, 3], [4, 2]]` | `4` | `3` | `2` |
| 2 | `[[1, 2], [5, 1], [1, 3], [1, 4]]` | `5` | `4` | `1` |

**Constraints:** `3 <= n <= 10^5`, `edges.length == n - 1`, `edges[i].length == 2`, `1 <= ui, vi <= n`, `ui != vi`, and `edges` represents a valid star graph.

---

## Key Intuition: Every Edge Touches the Center

<p align="center">
  <img src="assets/star_graph_flow_3d.svg" alt="3D isometric diagram of star graph topology and O(1) intersection of edges[0] and edges[1] for LeetCode 1791" width="100%" />
</p>

1. **Star Graph Degree Signature:** The center node has degree `n - 1` (connected to all other `n - 1` nodes), while every non-center leaf node has degree `1` (connected only to the center).
2. **Pigeonhole Intersection on Two Edges:** Since `n >= 3`, there are at least `n - 1 >= 2` edges. Any edge has the form `{center, leaf_i}` with distinct leaves `leaf_0 != leaf_1`.
3. **Constant-Time Deduction:** Therefore, `edges[0] ∩ edges[1] = {center}`. We only check whether `edges[0][0]` appears in `edges[1]`; if it does, `edges[0][0]` is the center, otherwise `edges[0][1]` is the center.

> [!IMPORTANT]
> Do **not** assume the center always appears at index `0` of an edge (`[center, leaf]`): edges are undirected, so the center can appear at either position `[u, v]` (for example `[[1, 2], [2, 3]]`). Always test `u == edges[1][0] or u == edges[1][1]`.

### Algorithm Flowchart

```mermaid
flowchart TD
    A["Read first two edges: u, v = edges[0] and a, b = edges[1]"] --> B{"Is u == a or u == b?"}
    B -- Yes --> C["u appears in both edges -> Return u"]
    B -- No --> D["u is a leaf in edges[0] -> Return v"]
```

---

## 3 Approaches Compared

<p align="center">
  <img src="assets/approach_comparison_3d.svg" alt="3D isometric comparison of Brute Force node scan, Better degree array, and Optimal O(1) two-edge intersection" width="100%" />
</p>

### Approach 1 · Brute Force (Node-by-Node Edge Scan)
- Iterate through every candidate node label `node` from `1` to `n = len(edges) + 1`, scan all `edges` to count how many edges contain `node`, and return the node whose degree equals `len(edges)`.
- Uses **`O(1)` auxiliary space**, at the cost of `O(n^2)` worst-case time.

```python
class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        m = len(edges)
        n = m + 1
        for node in range(1, n + 1):
            deg = 0
            for u, v in edges:
                if u == node or v == node:
                    deg += 1
            if deg == m:
                return node
        return -1
```

### Approach 2 · Better (Single-Pass Degree Frequency Array)
- Allocate `deg = [0] * (n + 1)` where `n = len(edges) + 1`, increment `deg[u]` and `deg[v]` for each edge `[u, v]`, and return the unique node with `deg[node] == len(edges)`.
- Drops time from `O(n^2)` to **`O(n)`** using **`O(n)`** space (and generalizes to arbitrary graphs where you need the full degree vector).

```python
class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        m = len(edges)
        deg = [0] * (m + 2)
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        for node in range(1, m + 2):
            if deg[node] == m:
                return node
        return -1
```

### Approach 3 · Optimal (`O(1)` Two-Edge Common Endpoint) ⭐ Optimal
- Unpack `u, v = edges[0]`. Return `u` if `u == edges[1][0] or u == edges[1][1]`, else return `v`.
- Achieves optimal **`O(1)`** time and **`O(1)`** space with just two integer comparisons.

```python
class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        u, v = edges[0]
        if u == edges[1][0] or u == edges[1][1]:
            return u
        return v
```

> [!TIP]
> You can also express Approach 3 in Python via set intersection `(set(edges[0]) & set(edges[1])).pop()`, which is concise, though direct tuple unpacking `u == edges[1][0] or u == edges[1][1]` avoids allocating two temporary `set` objects and translates directly to zero-allocation C11.

---

## Visual Dry Run (`edges = [[1, 2], [2, 3], [4, 2]]`)

```mermaid
flowchart LR
    E0["edges[0] = [1, 2] -> u=1, v=2"] --> E1["edges[1] = [2, 3] -> a=2, b=3"]
    E1 --> CHK{"Check u in {a, b}: 1 == 2 or 1 == 3?"}
    CHK -- False --> ANS["1 is a leaf -> Center must be v = 2"]
```

| Step | Inspected Values | Comparison | Conclusion | Output |
| :-: | :--- | :--- | :--- | :-: |
| `1` | `edges[0] = [1, 2]` | Unpack `u = 1`, `v = 2` | Candidate center is `1` or `2` | — |
| `2` | `edges[1] = [2, 3]` | Check `1 == 2 or 1 == 3` (`False`) | `1` cannot be the center | — |
| `3` | Return `v` | Since `edges[0]` must touch the center | `v = 2` is the center | **`2`** |

---

<details>
<summary><b>Edge Cases &amp; Correctness Proof (click to expand)</b></summary>

1. **Minimum star graph (`n = 3`, e.g., `[[1, 2], [1, 3]]`):** `u = 1, v = 2`; `1 == 1` is `True`, returns `1`.
2. **Center at second index of both edges (`[[2, 1], [3, 1]]`):** `u = 2, v = 1`; `2 == 3 or 2 == 1` is `False`, returns `v = 1`.
3. **Center equals `n` (`[[1, 3], [2, 3]]`):** `u = 1, v = 3`; `1 == 2 or 1 == 3` is `False`, returns `v = 3`.
4. **Why Two-Edge Intersection is mathematically exact:** Let `c` be the unique center of the star graph. By definition, every edge `e_i` has the form `{c, x_i}` where `x_i != c` and `x_i != x_j` for `i != j` (a star graph has no self-loops or duplicate edges). Hence `e_0 ∩ e_1 = {c, x_0} ∩ {c, x_1} = {c}`. Because `e_0 = {u, v}`, either `u == c` (so `u ∈ e_1`) or `u != c` (so `u ∉ e_1` and necessarily `v == c`).

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Node-by-Node Edge Scan | `O(n^2)` | `O(1)` | Brute Force | Counts incident edges for each `1..n` |
| 2. Degree Frequency Array | `O(n)` | `O(n)` | Graph Degree Counting | Single pass over all `n - 1` edges |
| 3. **Two-Edge Intersection** ⭐ | **`O(1)`** | **`O(1)`** | Star Graph Property | Only inspects `edges[0]` and `edges[1]` |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 8 common tests (3 approaches), 300 differential tests (all 3), and n=100000 stress test (center=73421) passed!
```
