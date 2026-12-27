"""
LeetCode 3894: Traffic Signal Color
Difficulty: Easy
Topics: Math, String, Simulation
Date: 2026-12-27
URL: https://leetcode.com/problems/traffic-signal-color/

Contains 3 distinct approaches:
1. Brute Force: Finite-domain state table simulation over [0..max(90, timer)]
2. Better: Data-driven disjoint interval rule table scan
3. Optimal: Direct O(1) conditional branching (zero allocations)
"""

from typing import List, Tuple


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Finite-Domain State Table Simulation)
    # ------------------------------------------------------------------
    def trafficSignal_brute_force(self, timer: int) -> str:
        """
        Idea:
            Under constraints 0 <= timer <= 1000, pre-populate an explicit
            per-second lookup table `states[0..limit]` where every slot starts
            as "Invalid", then assign:
              - states[0] = "Green"
              - states[30] = "Orange"
              - states[31..90] = "Red"
            Return states[timer] if 0 <= timer <= limit, else "Invalid".

        Time Complexity:
            O(U) where U = max(91, timer + 1) <= 1001 to initialize and fill
            the finite-domain state table.
        Space Complexity:
            O(U) for the state lookup array.
        """
        if timer < 0:
            return "Invalid"
        limit = max(91, timer + 1)
        states: List[str] = ["Invalid"] * limit
        states[0] = "Green"
        states[30] = "Orange"
        for t in range(31, 91):
            states[t] = "Red"
        return states[timer]

    # ------------------------------------------------------------------
    # Approach 2: Better (Disjoint Interval Rule Table Scan)
    # ------------------------------------------------------------------
    def trafficSignal_rules(self, timer: int) -> str:
        """
        Idea:
            Represent the signal specification as an ordered tuple of closed
            inclusive intervals `(low, high, label)`:
              - (0, 0, "Green")
              - (30, 30, "Orange")
              - (31, 90, "Red")
            Scan each rule in order and return the first matching label, or
            "Invalid" if none match.

        Time Complexity:
            O(R) where R = 3 fixed rules, i.e., O(1).
        Space Complexity:
            O(R) = O(1) for the compact interval table.
        """
        rules: Tuple[Tuple[int, int, str], ...] = (
            (0, 0, "Green"),
            (30, 30, "Orange"),
            (31, 90, "Red"),
        )
        for low, high, color in rules:
            if low <= timer <= high:
                return color
        return "Invalid"

    # ------------------------------------------------------------------
    # Approach 3: Optimal (Direct O(1) Conditional Dispatch)
    # ------------------------------------------------------------------
    def trafficSignal(self, timer: int) -> str:
        """
        Idea:
            The valid regions {0}, {30}, and (30, 90] are mutually disjoint,
            so evaluating the three boundary guards directly determines the
            signal state in constant time with zero auxiliary allocations.

        Time Complexity:
            O(1) — at most three integer comparisons.
        Space Complexity:
            O(1) — zero extra memory allocated.
        """
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"


def _run_tests() -> None:
    sol = Solution()

    common_cases = [
        (60, "Red"),
        (5, "Invalid"),
        (0, "Green"),
        (30, "Orange"),
        (31, "Red"),
        (90, "Red"),
        (91, "Invalid"),
        (1, "Invalid"),
        (29, "Invalid"),
        (1000, "Invalid"),
    ]

    for timer, expected in common_cases:
        r1 = sol.trafficSignal_brute_force(timer)
        r2 = sol.trafficSignal_rules(timer)
        r3 = sol.trafficSignal(timer)
        assert r1 == expected, f"Brute force failed on {timer}: got {r1}, expected {expected}"
        assert r2 == expected, f"Rules failed on {timer}: got {r2}, expected {expected}"
        assert r3 == expected, f"Optimal failed on {timer}: got {r3}, expected {expected}"

    # Exhaustive differential verification over the entire constraint domain [0..1000]
    exhaustive_count = 0
    for t in range(0, 1001):
        expected = sol.trafficSignal(t)
        assert sol.trafficSignal_brute_force(t) == expected
        assert sol.trafficSignal_rules(t) == expected
        exhaustive_count += 1

    print(
        f"All {len(common_cases)} common tests (3 approaches) and "
        f"{exhaustive_count} exhaustive domain tests [0..1000] passed!"
    )


if __name__ == "__main__":
    _run_tests()
