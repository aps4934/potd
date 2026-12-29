"""
LeetCode 3530: Maximum Profit from Valid Topological Order in DAG
Difficulty: Hard
Topics: Array, Dynamic Programming, Bit Manipulation, Graph Theory, Topological Sort, Bitmask
Date: 2026-12-29
URL: https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/

Contains 3 distinct approaches:
1. Brute Force: Backtracking over all valid topological orderings (Kahn-style in-degree DFS)
2. Better: Top-Down Bitmask DP with Memoization over valid order-ideal prefixes
3. Optimal: Bottom-Up Iterative Bitmask DP with Popcount Table & Unset-Bit Extraction
"""

import random
from typing import Dict, List, Tuple


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Backtracking over Topological Orders)
    # ------------------------------------------------------------------
    def maxProfit_brute_force(
        self, n: int, edges: List[List[int]], score: List[int]
    ) -> int:
        """
        Idea:
            Maintain the remaining in-degree `in_deg[u]` for every node `u` and
            adjacency lists `adj[u]`. At 1-based position `pos` (`1..n`), try
            every unvisited node `u` whose `in_deg[u] == 0`.
            Temporarily place `u` at `pos`, decrement `in_deg[v]` for all
            outgoing neighbors `v` of `u`, recurse to `pos + 1`, and restore
            `in_deg[v]` upon backtracking.

        Time Complexity:
            O(n! * n) in the worst case (when `edges` is empty, all `n!`
            permutations are valid topological orders).
        Space Complexity:
            O(n + E) for the adjacency list, in-degree array, and recursion stack.
        """
        adj: List[List[int]] = [[] for _ in range(n)]
        in_deg: List[int] = [0] * n
        for u, v in edges:
            adj[u].append(v)
            in_deg[v] += 1

        used: List[bool] = [False] * n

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

    # ------------------------------------------------------------------
    # Approach 2: Better (Top-Down Bitmask DP with Memoization)
    # ------------------------------------------------------------------
    def maxProfit_memo(
        self, n: int, edges: List[List[int]], score: List[int]
    ) -> int:
        """
        Idea:
            Represent the set of already-processed nodes by an `n`-bit integer
            `mask`. Precompute `prereq[u]`, a bitmask of all direct predecessors
            of `u` (`p -> u`). Node `u` is available to be placed next iff:
              1. `u` is not yet in `mask` (`(mask >> u) & 1 == 0`), and
              2. all predecessors of `u` are already in `mask`
                 (`(mask & prereq[u]) == prereq[u]`).

            Passing `pos` (1-based position = popcount(mask) + 1) avoids
            recomputing set bits and only visits reachable valid DAG prefixes
            (order ideals), memoized in a dictionary `memo[mask]`.

        Time Complexity:
            O(n * 2^n) in the worst case (often much smaller for dense DAGs,
            since invalid topological subsets are never explored).
        Space Complexity:
            O(2^n) in the worst case for `memo` and up to `O(n)` recursion stack.
        """
        prereq: List[int] = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        full_mask = (1 << n) - 1
        memo: Dict[int, int] = {full_mask: 0}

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

    # ------------------------------------------------------------------
    # Approach 3: Optimal (Bottom-Up Iterative Bitmask DP)
    # ------------------------------------------------------------------
    def maxProfit(
        self, n: int, edges: List[List[int]], score: List[int]
    ) -> int:
        """
        Idea:
            Use a flat DP array `dp[0 .. (1 << n) - 1]` initialized to `-1`
            with `dp[0] = 0`. A state `mask` is a valid topological prefix iff
            `dp[mask] >= 0`, so unreachable masks are skipped in O(1).

            Precompute `pop[mask]` via doubling (`O(2^n)` total) so the next
            1-based position is simply `pos = pop[mask] + 1` (Python 3.9+ safe,
            no `int.bit_count()`). Iterate only over unset bits of `mask` using
            `rem = full_mask ^ mask` and isolating the lowest set bit
            `lsb = rem & -rem` (`u = lsb.bit_length() - 1`). Whenever
            `(mask & prereq[u]) == prereq[u]`, push to `mask | lsb`.

        Time Complexity:
            O(n * 2^n) worst case with minimal constant factors (no recursion,
            no hash table overhead, skips unreachable masks and placed bits).
        Space Complexity:
            O(2^n) for `dp` and `pop`.
        """
        prereq: List[int] = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        full_mask = size - 1

        # Build popcount table in O(2^n) without Python 3.10+ int.bit_count()
        pop: List[int] = [0]
        while len(pop) < size:
            pop.extend([x + 1 for x in pop])

        dp: List[int] = [-1] * size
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


def _run_tests() -> None:
    sol = Solution()

    common_cases: List[Tuple[int, List[List[int]], List[int], int]] = [
        # Official Examples
        (2, [[0, 1]], [2, 3], 8),
        (3, [[0, 1], [0, 2]], [1, 6, 3], 25),
        # Single node
        (1, [], [42], 42),
        # Disconnected nodes (sort ascending by score for max profit)
        (4, [], [10, 1, 5, 3], 1 * 1 + 3 * 2 + 5 * 3 + 10 * 4),
        # Linear chain (unique topological order: 2 -> 0 -> 1)
        (3, [[2, 0], [0, 1]], [5, 2, 10], 10 * 1 + 5 * 2 + 2 * 3),
        # Diamond DAG: 0 -> 1, 0 -> 2, 1 -> 3, 2 -> 3
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [10, 2, 8, 1], 10 * 1 + 2 * 2 + 8 * 3 + 1 * 4),
        # Counter-greedy trap: delaying a high-score blocker vs unlocking a huge sink
        (4, [[0, 1], [2, 3]], [5, 100, 1, 2], 1 * 1 + 2 * 2 + 5 * 3 + 100 * 4),
        # Disconnected components with reversed node indices
        (5, [[4, 2], [2, 0], [3, 1]], [9, 8, 4, 3, 2], 2 * 1 + 3 * 2 + 4 * 3 + 8 * 4 + 9 * 5),
        # Dense 5-node DAG
        (5, [[0, 1], [0, 2], [1, 3], [2, 3], [1, 4], [3, 4]], [5, 1, 9, 4, 2], 5 * 1 + 1 * 2 + 9 * 3 + 4 * 4 + 2 * 5),
    ]

    for idx, (n, edges, score, expected) in enumerate(common_cases):
        r1 = sol.maxProfit_brute_force(n, edges, score)
        r2 = sol.maxProfit_memo(n, edges, score)
        r3 = sol.maxProfit(n, edges, score)
        assert r1 == expected, f"Case {idx} brute force failed: got {r1}, expected {expected}"
        assert r2 == expected, f"Case {idx} memo failed: got {r2}, expected {expected}"
        assert r3 == expected, f"Case {idx} optimal failed: got {r3}, expected {expected}"

    # Randomized differential verification across all 3 approaches (n <= 8)
    rng = random.Random(3530)
    small_diff = 0
    for n in range(1, 9):
        for _ in range(25):
            perm = list(range(n))
            rng.shuffle(perm)
            edges: List[List[int]] = []
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.random() < 0.45:
                        edges.append([perm[i], perm[j]])
            score = [rng.randint(1, 1000) for _ in range(n)]
            r1 = sol.maxProfit_brute_force(n, edges, score)
            r2 = sol.maxProfit_memo(n, edges, score)
            r3 = sol.maxProfit(n, edges, score)
            assert r1 == r2 == r3, f"Small mismatch (n={n}): {r1}, {r2}, {r3}"
            small_diff += 1

    # Randomized differential verification between Top-Down and Bottom-Up (n = 9..14)
    med_diff = 0
    for n in range(9, 15):
        for _ in range(15):
            perm = list(range(n))
            rng.shuffle(perm)
            edges = []
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.random() < 0.35:
                        edges.append([perm[i], perm[j]])
            score = [rng.randint(1, 100_000) for _ in range(n)]
            r2 = sol.maxProfit_memo(n, edges, score)
            r3 = sol.maxProfit(n, edges, score)
            assert r2 == r3, f"Medium mismatch (n={n}): {r2} vs {r3}"
            med_diff += 1

    # Max-constraint stress test (n = 22 layered DAG)
    n22 = 22
    edges22: List[List[int]] = []
    for u in range(n22 - 1):
        edges22.append([u, u + 1])
        if u + 3 < n22:
            edges22.append([u, u + 3])
    score22 = [((u * 37 + 13) % 100_000) + 1 for u in range(n22)]
    res22_memo = sol.maxProfit_memo(n22, edges22, score22)
    res22_opt = sol.maxProfit(n22, edges22, score22)
    assert res22_memo == res22_opt

    print(
        f"All {len(common_cases)} common tests (3 approaches), "
        f"{small_diff} small differential tests (all 3), "
        f"{med_diff} medium differential tests (2 DP approaches), "
        f"and n=22 stress test (profit={res22_opt}) passed!"
    )


if __name__ == "__main__":
    _run_tests()
