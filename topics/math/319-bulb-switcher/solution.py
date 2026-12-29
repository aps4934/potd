"""
LeetCode 319: Bulb Switcher
Difficulty: Medium
Topics: Math, Brainteaser
Date: 2026-12-24
URL: https://leetcode.com/problems/bulb-switcher/

Contains 3 distinct approaches:
1. Brute Force: Round-by-round toggle simulation over n bulbs (O(n log n) time, O(n) space)
2. Better: Binary search for the largest integer m with m^2 <= n (O(log n) time, O(1) space)
3. Optimal: Exact integer square root via math.isqrt(n) (O(1) time for 32-bit n, O(1) space)
"""

import math
from typing import List


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Round-by-Round Toggle Simulation)
    # ------------------------------------------------------------------
    def bulbSwitch_brute_force(self, n: int) -> int:
        """
        Idea:
            Model the n bulbs explicitly as a boolean list initialized to False (off).
            For each round r from 1 to n, toggle every r-th bulb (indices r - 1,
            2*r - 1, ...). Finally, count how many bulbs remain True (on).

        Time Complexity:
            O(n log n), since round r performs floor(n / r) toggles and
            sum_{r=1}^{n} (n / r) = n * H_n = O(n log n).
        Space Complexity:
            O(n) for storing the state of all n bulbs.
        """
        if n <= 0:
            return 0

        bulbs: List[bool] = [False] * n
        for step in range(1, n + 1):
            for idx in range(step - 1, n, step):
                bulbs[idx] = not bulbs[idx]
        return sum(bulbs)

    # ------------------------------------------------------------------
    # Approach 2: Better (Divisor-Parity Insight + Binary Search)
    # ------------------------------------------------------------------
    def bulbSwitch_binary_search(self, n: int) -> int:
        """
        Idea:
            Bulb k (1 <= k <= n) is toggled in round r iff r divides k.
            Divisors d and k / d pair up and cancel each other's toggles, EXCEPT
            when d == k / d (i.e., k is a perfect square). Therefore, a bulb ends
            ON iff its index is a perfect square 1^2, 2^2, ..., m^2 <= n.
            Binary search over [0, n] for the largest integer m such that m * m <= n.

        Time Complexity:
            O(log n) binary search iterations.
        Space Complexity:
            O(1) auxiliary space.
        """
        if n <= 1:
            return n

        low, high = 1, n
        ans = 1
        while low <= high:
            mid = low + (high - low) // 2
            sq = mid * mid
            if sq == n:
                return mid
            if sq < n:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
        return ans

    # ------------------------------------------------------------------
    # Approach 3: Optimal (Exact Integer Square Root)
    # ------------------------------------------------------------------
    def bulbSwitch(self, n: int) -> int:
        """
        Idea:
            The number of perfect squares in [1, n] is simply floor(sqrt(n)).
            Using math.isqrt(n) (exact integer Newton square root, Python 3.8+)
            computes floor(sqrt(n)) without floating-point rounding error.

        Time Complexity:
            O(1) for bounded 32-bit constraints (0 <= n <= 10^9); O(log log n) bit-wise.
        Space Complexity:
            O(1) auxiliary space.
        """
        return math.isqrt(n)


def _run_tests() -> None:
    sol = Solution()

    # Exact verification across all n from 0 to 100 against O(n log n) simulation.
    for n in range(101):
        expected = sol.bulbSwitch_brute_force(n)
        res_bs = sol.bulbSwitch_binary_search(n)
        res_opt = sol.bulbSwitch(n)
        assert res_bs == expected, f"Binary search failed at n={n}: got {res_bs}, expected {expected}"
        assert res_opt == expected, f"Optimal failed at n={n}: got {res_opt}, expected {expected}"

    # Targeted boundary cases (perfect squares, neighbors, large constraints up to 10^9).
    edge_cases = [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 1),
        (4, 2),
        (8, 2),
        (9, 3),
        (15, 3),
        (16, 4),
        (99, 9),
        (100, 10),
        (999999, 999),
        (1000000, 1000),
        (999999999, 31622),
        (1000000000, 31622),
        (1000000000 + 1, 31622),
    ]
    for n, expected in edge_cases:
        res_bs = sol.bulbSwitch_binary_search(n)
        res_opt = sol.bulbSwitch(n)
        assert res_bs == expected, f"Binary search failed at n={n}: got {res_bs}, expected {expected}"
        assert res_opt == expected, f"Optimal failed at n={n}: got {res_opt}, expected {expected}"

    print(
        "All 101 exhaustive simulation checks (0..100) and "
        f"{len(edge_cases)} boundary/large-n tests passed!"
    )


if __name__ == "__main__":
    _run_tests()
