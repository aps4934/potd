"""
LeetCode 1791: Find Center of Star Graph
Difficulty: Easy
Topics: Graph Theory
Date: 2026-12-31
URL: https://leetcode.com/problems/find-center-of-star-graph/

Contains 3 distinct approaches:
1. Brute Force: Node-by-node edge scan counting degree for each candidate node 1..n
2. Better: Single-pass degree array counting across all edges
3. Optimal: O(1) two-edge intersection checking the common endpoint of edges[0] and edges[1]
"""

import random
from typing import List, Tuple


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Node-by-Node Edge Scan)
    # ------------------------------------------------------------------
    def findCenter_brute_force(self, edges: List[List[int]]) -> int:
        """
        Idea:
            A star graph with `n - 1` edges has `n = len(edges) + 1` nodes
            labeled `1..n`, where the center node has degree `n - 1`.
            For every candidate node `node` in `1..n`, scan all edges and
            count how many edges are incident to `node`. Return the node
            whose degree equals `n - 1`.

        Time Complexity:
            O(n^2) in the worst case when the center is near `n`.
        Space Complexity:
            O(1) auxiliary space.
        """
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

    # ------------------------------------------------------------------
    # Approach 2: Better (Single-Pass Degree Frequency Array)
    # ------------------------------------------------------------------
    def findCenter_degree(self, edges: List[List[int]]) -> int:
        """
        Idea:
            Maintain a degree array `deg` of size `n + 1` (where `n = len(edges) + 1`).
            Iterate through each edge `[u, v]` once, incrementing `deg[u]` and `deg[v]`.
            Return the unique node whose degree equals `len(edges)` (or equivalently `> 1`).

        Time Complexity:
            O(n) to traverse all `n - 1` edges and locate the center.
        Space Complexity:
            O(n) for the `deg` array of length `n + 1`.
        """
        m = len(edges)
        deg: List[int] = [0] * (m + 2)
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        for node in range(1, m + 2):
            if deg[node] == m:
                return node
        return -1

    # ------------------------------------------------------------------
    # Approach 3: Optimal (O(1) Two-Edge Common Endpoint Intersection)
    # ------------------------------------------------------------------
    def findCenter(self, edges: List[List[int]]) -> int:
        """
        Idea:
            Every edge in a star graph connects the unique center node to a leaf.
            Therefore, the center must appear in both `edges[0]` and `edges[1]`.
            Check whether `edges[0][0]` appears in `edges[1]`; if so, it is the
            center, otherwise `edges[0][1]` is guaranteed to be the center.

        Time Complexity:
            O(1) constant time (at most two equality comparisons).
        Space Complexity:
            O(1) constant auxiliary space.
        """
        u, v = edges[0]
        if u == edges[1][0] or u == edges[1][1]:
            return u
        return v


def _make_star(n: int, center: int, rng: random.Random) -> List[List[int]]:
    edges: List[List[int]] = []
    for node in range(1, n + 1):
        if node == center:
            continue
        if rng.random() < 0.5:
            edges.append([center, node])
        else:
            edges.append([node, center])
    rng.shuffle(edges)
    return edges


def _run_tests() -> None:
    sol = Solution()

    common_cases: List[Tuple[List[List[int]], int]] = [
        # Official Examples
        ([[1, 2], [2, 3], [4, 2]], 2),
        ([[1, 2], [5, 1], [1, 3], [1, 4]], 1),
        # Edge Cases (n = 3 minimum star graphs & varied orientations)
        ([[1, 2], [1, 3]], 1),
        ([[2, 1], [3, 1]], 1),
        ([[1, 3], [2, 3]], 3),
        ([[3, 2], [1, 2]], 2),
        ([[5, 4], [2, 4], [4, 1], [3, 4]], 4),
        ([[6, 2], [6, 3], [4, 6], [6, 1], [5, 6]], 6),
    ]

    for idx, (edges, expected) in enumerate(common_cases):
        r1 = sol.findCenter_brute_force(edges)
        r2 = sol.findCenter_degree(edges)
        r3 = sol.findCenter(edges)
        assert r1 == expected, f"Case {idx} brute force failed: got {r1}, expected {expected}"
        assert r2 == expected, f"Case {idx} degree failed: got {r2}, expected {expected}"
        assert r3 == expected, f"Case {idx} optimal failed: got {r3}, expected {expected}"

    # Differential randomized testing across all 3 approaches
    rng = random.Random(1791)
    diff_count = 0
    for n in range(3, 53):
        for _ in range(6):
            center = rng.randint(1, n)
            edges = _make_star(n, center, rng)
            r1 = sol.findCenter_brute_force(edges)
            r2 = sol.findCenter_degree(edges)
            r3 = sol.findCenter(edges)
            assert r1 == r2 == r3 == center, (
                f"Differential mismatch on n={n}, center={center}: {r1}, {r2}, {r3}"
            )
            diff_count += 1

    # Max-constraint stress test (n = 100,000)
    stress_n = 100_000
    stress_center = 73_421
    stress_edges = _make_star(stress_n, stress_center, rng)
    res_deg = sol.findCenter_degree(stress_edges)
    res_opt = sol.findCenter(stress_edges)
    assert res_deg == res_opt == stress_center, f"Stress mismatch: {res_deg} vs {res_opt}"

    print(
        f"All {len(common_cases)} common tests (3 approaches), "
        f"{diff_count} differential tests (all 3), "
        f"and n={stress_n} stress test (center={res_opt}) passed!"
    )


if __name__ == "__main__":
    _run_tests()
