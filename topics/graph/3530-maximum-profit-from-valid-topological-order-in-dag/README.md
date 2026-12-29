# 3530. Maximum Profit from Valid Topological Order in DAG

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--29-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-Dynamic_Programming-8b5cf6?style=for-the-badge" alt="Dynamic Programming" />
  <img src="https://img.shields.io/badge/Topic-Topological_Sort-0ea5e9?style=for-the-badge" alt="Topological Sort" />
  <img src="https://img.shields.io/badge/Topic-Bitmask-f59e0b?style=for-the-badge" alt="Bitmask" />
</p>

<p align="center">
  <img src="assets/dag_profit_hero_3d.jpg" alt="3D isometric illustration of LeetCode 3530 showing Node 0 at pos 1 (+1), Node 2 at pos 2 (+6), Node 1 at pos 3 (+18), and total profit 25" width="100%" />
</p>

- **LeetCode Link:** [3530. Maximum Profit from Valid Topological Order in DAG](https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + 299 differential tests + `n = 22` stress test)
- **Daily Folder:** [`daily_problems/2026-12-29/`](../../../daily_problems/2026-12-29/)
- **Topic Folder(s):**
  - [`topics/array/3530-maximum-profit-from-valid-topological-order-in-dag/`](../../array/3530-maximum-profit-from-valid-topological-order-in-dag/)
  - [`topics/dynamic-programming/3530-maximum-profit-from-valid-topological-order-in-dag/`](../../dynamic-programming/3530-maximum-profit-from-valid-topological-order-in-dag/)
  - [`topics/bit-manipulation/3530-maximum-profit-from-valid-topological-order-in-dag/`](../../bit-manipulation/3530-maximum-profit-from-valid-topological-order-in-dag/)
  - [`topics/graph/3530-maximum-profit-from-valid-topological-order-in-dag/`](../../graph/3530-maximum-profit-from-valid-topological-order-in-dag/)
  - [`topics/topological-sort/3530-maximum-profit-from-valid-topological-order-in-dag/`](../../topological-sort/3530-maximum-profit-from-valid-topological-order-in-dag/)
  - [`topics/bitmask/3530-maximum-profit-from-valid-topological-order-in-dag/`](../../bitmask/3530-maximum-profit-from-valid-topological-order-in-dag/)

---

## Problem Statement

You are given a **Directed Acyclic Graph (DAG)** with `n` nodes labeled from `0` to `n - 1`, represented by a 2D array `edges` where `edges[i] = [u_i, v_i]` indicates a directed edge from `u_i` to `v_i`. Each node `i` has an associated integer `score[i]`.

You must process all `n` nodes in a **valid topological order** (if `u -> v`, then `u` appears before `v`), assigning each node its **1-based position** (`1, 2, ..., n`) in that ordering.

Return the **maximum** possible profit `sum(score[node] * pos[node])` achievable across all valid topological orders.

> [!NOTE]
> The constraint `1 <= n <= 22` is the telltale signature of **Bitmask Dynamic Programming** (`2^22 = 4,194,304` states). Meanwhile, the maximum profit is bounded by `10^5 * (22 * 23 / 2) = 25,300,000`, which fits comfortably inside a signed 32-bit integer.

### Examples

| # | `n` | `edges` | `score` | Optimal Topological Order | Profit Calculation | Output |
| :-: | :-: | :--- | :--- | :--- | :--- | :-: |
| 1 | `2` | `[[0, 1]]` | `[2, 3]` | `[0, 1]` | `2*1 + 3*2` | `8` |
| 2 | `3` | `[[0, 1], [0, 2]]` | `[1, 6, 3]` | `[0, 2, 1]` | `1*1 + 3*2 + 6*3` | `25` |

**Constraints:** `1 <= n == score.length <= 22`, `1 <= score[i] <= 10^5`, `0 <= edges.length <= n * (n - 1) / 2`, guaranteed DAG with no duplicate edges or self-loops.

---

## Key Intuition: Order-Ideal Bitmask DP with Prerequisite Masks

<p align="center">
  <img src="assets/dag_bitmask_dp_3d.svg" alt="3D isometric diagram of DAG prerequisite bitmasks and Bitmask DP order-ideal state lattice" width="100%" />
</p>

1. **Why order-agnostic subsets are sufficient DP states:** Suppose we have already placed some subset of nodes `S`, encoded as an `n`-bit integer `mask`. Regardless of *how* `S` was ordered internally, the next node placed after `S` always receives the exact same 1-based multiplier `pos = popcount(mask) + 1`, and the set of remaining prerequisites depends **only** on which nodes are in `S` (i.e., on `mask`).
2. **`O(1)` prerequisite readiness check:** Precompute a bitmask `prereq[u]` for each node `u`, where bit `p` is `1` iff there is a directed edge `p -> u`. Then all prerequisites of `u` have been placed iff `(mask & prereq[u]) == prereq[u]`.
3. **Prune unreachable subsets:** Only `mask` values reachable from `0` (the **order ideals** / lower sets of the DAG) represent valid topological prefixes. Initializing `dp = [-1] * (1 << n)` with `dp[0] = 0` and skipping `dp[mask] < 0` restricts transitions strictly to valid prefixes.

> [!IMPORTANT]
> Always verify **both** conditions before transitioning from `mask` to `mask | (1 << u)`:
> 1. `(mask & (1 << u)) == 0` (`u` has not been placed yet), and
> 2. `(mask & prereq[u]) == prereq[u]` (every predecessor of `u` is already in `mask`).

### Algorithm Flowchart

```mermaid
flowchart TD
    A["Build prereq[v] |= (1 << u) for each edge u -> v"] --> B["Precompute pop[0..2^n-1] and dp = [-1] * 2^n, dp[0] = 0"]
    B --> C["Loop mask = 0 .. (1 << n) - 2"]
    C --> D{"dp[mask] >= 0?"}
    D -- No --> C
    D -- Yes --> E["pos = pop[mask] + 1; rem = full_mask ^ mask"]
    E --> F{"While rem != 0: lsb = rem & -rem, u = lsb.bit_length() - 1"}
    F --> G{"(mask & prereq[u]) == prereq[u]?"}
    G -- Yes --> H["dp[mask | lsb] = max(dp[mask | lsb], dp[mask] + score[u] * pos)"]
    G -- No --> I["Skip u"]
    H --> J["rem ^= lsb"]
    I --> J
    J --> F
    F -- Done --> C
    C -- Finished --> K["Return dp[(1 << n) - 1]"]
```

---

## 3 Approaches Compared

<p align="center">
  <img src="assets/approach_comparison_3d.svg" alt="3D isometric comparison of Kahn Backtracking, Top-Down Bitmask Memoization, and Bottom-Up Bitmask DP" width="100%" />
</p>

### Approach 1 · Brute Force (Backtracking over Valid Topological Orders)
- Maintain `in_deg[u]` and adjacency lists `adj[u]`. At position `pos` (`1..n`), recursively pick every unused node `u` with `in_deg[u] == 0`, decrement its neighbors' in-degrees, recurse to `pos + 1`, and backtrack.
- Simple baseline for small graphs, but takes `O(n! * n)` time when `edges` is sparse (`n!` orderings when `edges = []`).

```python
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        adj = [[] for _ in range(n)]
        in_deg = [0] * n
        for u, v in edges:
            adj[u].append(v)
            in_deg[v] += 1

        used = [False] * n

        def dfs(pos: int) -> int:
            if pos > n:
                return 0
            best = 0
            for u in range(n):
                if not used[u] and in_deg[u] == 0:
                    used[u] = True
                    for v in adj[u]:
                        in_deg[v] -= 1
                    cand = score[u] * pos + dfs(pos + 1)
                    if cand > best:
                        best = cand
                    for v in adj[u]:
                        in_deg[v] += 1
                    used[u] = False
            return best

        return dfs(1)
```

### Approach 2 · Better (Top-Down Bitmask DP with Memoization)
- Precompute `prereq[u]` and run recursive `dfs(mask, pos)` memoized in a dictionary `memo`.
- Explores **only** valid DAG order ideals (`2^n` worst case, much smaller for dense DAGs) and drops time complexity from `O(n! * n)` to `O(n * 2^n)`.

```python
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        full_mask = (1 << n) - 1
        memo = {full_mask: 0}

        def dfs(mask: int, pos: int) -> int:
            if mask in memo:
                return memo[mask]
            best = 0
            for u in range(n):
                bit = 1 << u
                if (mask & bit) == 0 and (mask & prereq[u]) == prereq[u]:
                    cand = score[u] * pos + dfs(mask | bit, pos + 1)
                    if cand > best:
                        best = cand
            memo[mask] = best
            return best

        return dfs(0, 1)
```

### Approach 3 · Optimal (Bottom-Up Iterative Bitmask DP) ⭐ Optimal
- Eliminates recursion and dictionary hashing by using a flat `dp[0 .. 2^n - 1]` table (`-1` sentinel for unreachable states) and an `O(2^n)` doubled `popcount` table.
- Iterates strictly over unset bits via `rem = full_mask ^ mask` and `lsb = rem & -rem` (`u = lsb.bit_length() - 1`, Python 3.9+ compatible).

```python
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        full_mask = size - 1

        pop = [0]
        while len(pop) < size:
            pop.extend([x + 1 for x in pop])

        dp = [-1] * size
        dp[0] = 0

        for mask in range(full_mask):
            cur = dp[mask]
            if cur < 0:
                continue
            pos = pop[mask] + 1
            rem = full_mask ^ mask
            while rem:
                lsb = rem & -rem
                u = lsb.bit_length() - 1
                if (mask & prereq[u]) == prereq[u]:
                    nxt = mask | lsb
                    cand = cur + score[u] * pos
                    if cand > dp[nxt]:
                        dp[nxt] = cand
                rem ^= lsb

        return dp[full_mask]
```

> [!TIP]
> **Why greedy "pick smallest available score first" fails!** Consider `n = 4, edges = [[0, 1], [2, 3]], score = [5, 100, 1, 2]`. Initially `0` (score 5) and `2` (score 1) are available. Even if `score[0]` were `1` and `score[2]` were `2`, picking a slightly larger blocker early can unlock a massive `score[1] = 100` at a later multiplier, or conversely we may want to place `2` (`1`) and `3` (`2`) **before** `0` (`5`) so that `0` and `1` get positions `3` and `4` (`1*1 + 2*2 + 5*3 + 100*4 = 420`). Bitmask DP evaluates every valid prefix order cleanly.

---

## Visual Dry Run (`n = 3, edges = [[0, 1], [0, 2]], score = [1, 6, 3]`)

```mermaid
flowchart LR
    M0["mask=000\ndp=0, pos=1"] -->|"+node 0: 1*1=+1"| M1["mask=001\ndp=1, pos=2"]
    M1 -->|"+node 1: 6*2=+12"| M3["mask=011\ndp=13, pos=3"]
    M1 -->|"+node 2: 3*2=+6"| M5["mask=101\ndp=7, pos=3"]
    M3 -->|"+node 2: 3*3=+9"| M7A["mask=111 (22)"]
    M5 -->|"+node 1: 6*3=+18"| M7B["mask=111 (25 Best)"]
```

| `mask` (binary) | `dp[mask]` | `pos = pop + 1` | Eligible `u` (`(mask & prereq[u]) == prereq[u]`) | Transition Profit | Target `nxt` | Updated `dp[nxt]` |
| :---: | :-: | :-: | :--- | :--- | :---: | :-: |
| `000` (`0`) | `0` | `1` | `u = 0` (`prereq[0] = 000`) | `0 + 1 * 1 = 1` | `001` (`1`) | `1` |
| `001` (`1`) | `1` | `2` | `u = 1` (`prereq[1] = 001`), `u = 2` (`prereq[2] = 001`) | `1 + 6 * 2 = 13`, `1 + 3 * 2 = 7` | `011` (`3`), `101` (`5`) | `13`, `7` |
| `010` (`2`) | `-1` | — | *Skipped (unreachable: node `0` missing)* | — | — | — |
| `011` (`3`) | `13` | `3` | `u = 2` | `13 + 3 * 3 = 22` | `111` (`7`) | `22` |
| `100` (`4`) | `-1` | — | *Skipped (unreachable: node `0` missing)* | — | — | — |
| `101` (`5`) | `7` | `3` | `u = 1` | `7 + 6 * 3 = 25` | `111` (`7`) | **`25`** |
| `110` (`6`) | `-1` | — | *Skipped (unreachable: node `0` missing)* | — | — | — |

---

<details>
<summary><b>Edge Cases &amp; Bitmask Order-Ideal Proof (click to expand)</b></summary>

1. **Single node (`n = 1, edges = []`):** `full_mask = 1`, `dp[0] = 0` transitions with `u = 0` at `pos = 1` to `dp[1] = score[0]`.
2. **Empty edge list (`edges = []`):** Every `prereq[u] = 0`. By the rearrangement inequality, placing scores in non-decreasing order (`score[i_1] <= ... <= score[i_n]`) maximizes `sum(score[i_k] * k)`. Both DP approaches naturally discover this ordering.
3. **Linear chain (`u_0 -> u_1 -> ... -> u_{n-1}`):** Only `n + 1` masks are reachable (`dp[mask] >= 0`), so the inner loop executes only `n` transitions total!
4. **Why `dp[full_mask]` is guaranteed valid and optimal:** Every transition `mask -> mask | (1 << u)` appends a node `u` whose entire predecessor set `prereq[u]` already lies in `mask`. By induction on `popcount(mask)`, every path from `0` to `mask` corresponds to a valid topological prefix of length `popcount(mask)`, and `dp[mask]` stores the maximum prefix score over all valid topological orderings of `mask`. Since the graph is a finite DAG, at least one valid topological ordering of all `n` nodes exists, guaranteeing `dp[full_mask] > 0`.

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Kahn Backtracking | `O(n! * n)` | `O(n + E)` | Brute Force DFS | Explores every topological permutation |
| 2. Top-Down Bitmask Memo | `O(n * 2^n)` | `O(2^n)` | Memoized DFS | Visits only reachable order ideals; dict overhead |
| 3. **Bottom-Up Bitmask DP** ⭐ | **`O(n * 2^n)`** | **`O(2^n)`** | Iterative Bitmask DP | Flat array, `dp[mask] < 0` pruning, `lsb = rem & -rem` |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 9 common tests (3 approaches), 200 small differential tests (all 3), 90 medium differential tests (2 DP approaches), and n=22 stress test (profit=134596) passed!
```
