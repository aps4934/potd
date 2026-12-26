"""
LeetCode 3842: Toggle Light Bulbs
Difficulty: Easy
Topics: Array, Hash Table, Sorting, Simulation
Date: 2026-12-26
URL: https://leetcode.com/problems/toggle-light-bulbs/

Contains 3 distinct approaches:
1. Brute Force: Direct active-list simulation (linear membership scan + sort)
2. Better: Sorting + consecutive run-length parity grouping (no extra lookup table)
3. Optimal: Fixed-domain boolean toggle array + ascending index sweep (O(n + M))
"""

from typing import List


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Direct Active-List Toggle Simulation)
    # ------------------------------------------------------------------
    def toggleLightBulbs_brute_force(self, bulbs: List[int]) -> List[int]:
        """
        Idea:
            Maintain a list `active` holding the labels of bulbs that are currently ON.
            For each toggle `b` in `bulbs`:
              - If `b` is already in `active`, remove it (switch OFF).
              - Otherwise, append `b` (switch ON).
            Finally sort `active` in ascending order and return it.

        Time Complexity:
            O(n^2 + n log n) = O(n^2), where n = len(bulbs), because checking
            `b in active` and removing `b` each take O(n) in the worst case.
        Space Complexity:
            O(n) (bounded by min(n, 100) distinct active bulbs).
        """
        active: List[int] = []
        for b in bulbs:
            if b in active:
                active.remove(b)
            else:
                active.append(b)
        active.sort()
        return active

    # ------------------------------------------------------------------
    # Approach 2: Better (Sorting + Consecutive Run-Length Parity Scan)
    # ------------------------------------------------------------------
    def toggleLightBulbs_sort(self, bulbs: List[int]) -> List[int]:
        """
        Idea:
            Toggle order is commutative: a bulb ends ON if and only if it is
            toggled an odd number of times. Sorting a copy of `bulbs` groups
            identical bulb labels together in ascending order. Scan each maximal
            run `ordered[i..j-1]`; whenever the run length `j - i` is odd,
            append `ordered[i]` to the result.

        Time Complexity:
            O(n log n) due to sorting `bulbs`, followed by an O(n) linear scan.
        Space Complexity:
            O(n) for the sorted copy `ordered` (avoids mutating input).
        """
        ordered: List[int] = sorted(bulbs)
        res: List[int] = []
        n = len(ordered)
        i = 0
        while i < n:
            j = i + 1
            while j < n and ordered[j] == ordered[i]:
                j += 1
            if (j - i) % 2 == 1:
                res.append(ordered[i])
            i = j
        return res

    # ------------------------------------------------------------------
    # Approach 3: Optimal (Boolean State Array + Ascending Sweep)
    # ------------------------------------------------------------------
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        """
        Idea:
            Every bulb label satisfies 1 <= bulbs[i] <= 100. Allocate a boolean
            state array `is_on` indexed by bulb label up to `max(bulbs)` (at most 100).
            Flip `is_on[b] = not is_on[b]` for every `b` in `bulbs`, then sweep
            indices 1..max_bulb in ascending order to collect every ON bulb.
            Because indices are visited in increasing order, no sorting is needed.

        Time Complexity:
            O(n + M), where n = len(bulbs) and M = max(bulbs) <= 100, which is
            O(n) under the problem's fixed domain [1, 100].
        Space Complexity:
            O(M) = O(1) auxiliary space (at most 101 booleans), excluding output.
        """
        if not bulbs:
            return []
        max_bulb = max(bulbs)
        is_on: List[bool] = [False] * (max_bulb + 1)
        for b in bulbs:
            is_on[b] = not is_on[b]
        return [b for b in range(1, max_bulb + 1) if is_on[b]]


def _run_tests() -> None:
    sol = Solution()

    common_cases = [
        ([10, 30, 20, 10], [20, 30]),
        ([100, 100], []),
        ([1], [1]),
        ([5, 5, 5], [5]),
        ([4, 2, 4, 2, 1], [1]),
        ([100, 1, 50, 1, 100, 50, 50], [50]),
        ([3, 1, 4, 1, 5, 9, 2, 6, 5, 3], [2, 4, 6, 9]),
        ([42, 42, 42, 42], []),
        ([10, 20, 30, 40, 50], [10, 20, 30, 40, 50]),
        ([7, 7, 8, 8, 9, 9, 7], [7]),
    ]

    for bulbs, expected in common_cases:
        r1 = sol.toggleLightBulbs_brute_force(list(bulbs))
        r2 = sol.toggleLightBulbs_sort(list(bulbs))
        r3 = sol.toggleLightBulbs(list(bulbs))
        assert r1 == expected, f"Brute force failed on {bulbs}: got {r1}, expected {expected}"
        assert r2 == expected, f"Sort failed on {bulbs}: got {r2}, expected {expected}"
        assert r3 == expected, f"Optimal failed on {bulbs}: got {r3}, expected {expected}"

    # Differential randomized-style deterministic patterns across lengths 1..100
    diff_count = 0
    for seed in range(1, 61):
        arr = [((seed * 17 + i * 31) % 100) + 1 for i in range((seed % 25) + 1)]
        expected = sol.toggleLightBulbs(arr)
        assert sol.toggleLightBulbs_brute_force(arr) == expected
        assert sol.toggleLightBulbs_sort(arr) == expected
        diff_count += 1

    print(
        f"All {len(common_cases)} common tests (3 approaches) and "
        f"{diff_count} differential tests passed!"
    )


if __name__ == "__main__":
    _run_tests()
