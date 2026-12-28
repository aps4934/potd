"""
LeetCode 3964: Minimum Lights to Illuminate a Road
Difficulty: Medium
Topics: Array, Prefix Sum
Date: 2026-12-28
URL: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/

Contains 3 distinct approaches:
1. Brute Force: Direct range marking + greedy left-to-right jump
2. Better: Interval collection, sorting/merging, and ceil(gap / 3) calculation
3. Optimal: Difference array + single prefix-sum greedy sweep
"""

import random
from typing import List, Tuple


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Direct Range Marking + Greedy Jump)
    # ------------------------------------------------------------------
    def minLights_brute_force(self, lights: List[int]) -> int:
        """
        Idea:
            Allocate a boolean array `visible[0..n-1]` initialized to False.
            For each working bulb at index `i` with radius `v = lights[i] > 0`,
            directly loop over every index `k` in `[max(0, i - v), min(n - 1, i + v)]`
            and mark `visible[k] = True`.

            Then scan left to right from `i = 0`:
              - If `visible[i]` is True, advance `i += 1`.
              - Otherwise, install an additional bulb at `min(n - 1, i + 1)`
                (covering `i`, `i + 1`, and `i + 2`), increment the answer, and
                jump `i += 3`.

        Time Complexity:
            O(n^2) in the worst case when many bulbs have large radii `v ~ n`.
        Space Complexity:
            O(n) for the `visible` boolean array.
        """
        n = len(lights)
        visible: List[bool] = [False] * n
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                for k in range(left, right + 1):
                    visible[k] = True

        added = 0
        i = 0
        while i < n:
            if not visible[i]:
                added += 1
                i += 3
            else:
                i += 1
        return added

    # ------------------------------------------------------------------
    # Approach 2: Better (Interval Sorting, Merging & Dark-Gap Formula)
    # ------------------------------------------------------------------
    def minLights_intervals(self, lights: List[int]) -> int:
        """
        Idea:
            Convert every working bulb (`v = lights[i] > 0`) into a closed
            illuminated interval `[max(0, i - v), min(n - 1, i + v)]`.
            Sort these intervals and merge overlapping or adjacent ones.

            Every maximal contiguous dark gap of length `L` requires at least
            `ceil(L / 3) = (L + 2) // 3` additional bulbs (each additional bulb
            covers at most 3 contiguous positions `[j - 1, j + 1]`). Because
            any interior visible block has length >= 3, no single additional bulb
            can ever bridge two separate dark gaps.

        Time Complexity:
            O(n log n) due to sorting up to `n` intervals.
        Space Complexity:
            O(n) to store the intervals.
        """
        n = len(lights)
        intervals: List[Tuple[int, int]] = []
        for i, v in enumerate(lights):
            if v > 0:
                intervals.append((max(0, i - v), min(n - 1, i + v)))

        if not intervals:
            return (n + 2) // 3

        intervals.sort()
        added = 0
        covered_end = -1

        for left, right in intervals:
            if left > covered_end + 1:
                gap_len = left - (covered_end + 1)
                added += (gap_len + 2) // 3
            if right > covered_end:
                covered_end = right

        if covered_end < n - 1:
            tail_gap = (n - 1) - covered_end
            added += (tail_gap + 2) // 3

        return added

    # ------------------------------------------------------------------
    # Approach 3: Optimal (Difference Array + Prefix-Sum Greedy Sweep)
    # ------------------------------------------------------------------
    def minLights(self, lights: List[int]) -> int:
        """
        Idea:
            Use a difference array `diff[0..n]` to record every working bulb's
            coverage interval `[L, R]` in O(1) time per bulb:
              diff[L] += 1
              diff[R + 1] -= 1

            Next, perform a single linear sweep `i = 0..n-1` maintaining the
            running prefix sum `active += diff[i]` (number of working bulbs
            covering `i`) and `covered_until` (rightmost position covered by any
            newly installed bulb, initially `-1`):
              - If `active == 0` and `i > covered_until`, position `i` is dark.
              - Install a new bulb as far right as possible while covering `i`,
                namely at `min(n - 1, i + 1)`, which extends coverage to
                `covered_until = i + 2`, and increment `added`.

        Time Complexity:
            O(n) — two linear passes over the road of length `n`.
        Space Complexity:
            O(n) — difference array of length `n + 1`.
        """
        n = len(lights)
        diff: List[int] = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        added = 0
        active = 0
        covered_until = -1
        for i in range(n):
            active += diff[i]
            if active == 0 and i > covered_until:
                added += 1
                covered_until = i + 2

        return added


def _run_tests() -> None:
    sol = Solution()

    common_cases: List[Tuple[List[int], int]] = [
        ([0, 0, 0, 0], 2),
        ([0, 0, 0, 2, 0], 1),
        ([0], 1),
        ([1], 0),
        ([0, 0, 0], 1),
        ([0, 0, 0, 0, 0], 2),
        ([1, 0, 0, 0, 1], 1),
        ([0, 1, 0, 0, 1, 0], 0),
        ([2, 0, 0, 0, 0, 0, 2], 1),
        ([0, 0, 1, 0, 0, 0, 0, 1, 0], 2),
        ([3, 0, 0, 0, 0, 0, 0], 1),
        ([0, 0, 0, 0, 0, 0, 0], 3),
    ]

    for idx, (lights, expected) in enumerate(common_cases):
        r1 = sol.minLights_brute_force(lights)
        r2 = sol.minLights_intervals(lights)
        r3 = sol.minLights(lights)
        assert r1 == expected, f"Case {idx} brute force failed: got {r1}, expected {expected}"
        assert r2 == expected, f"Case {idx} intervals failed: got {r2}, expected {expected}"
        assert r3 == expected, f"Case {idx} optimal failed: got {r3}, expected {expected}"

    # Deterministic randomized differential verification across all 3 approaches
    rng = random.Random(3964)
    diff_count = 0
    for n in range(1, 35):
        for _ in range(10):
            arr = [0 if rng.random() < 0.72 else rng.randint(1, n) for _ in range(n)]
            r1 = sol.minLights_brute_force(arr)
            r2 = sol.minLights_intervals(arr)
            r3 = sol.minLights(arr)
            assert r1 == r2 == r3, f"Mismatch on {arr}: {r1}, {r2}, {r3}"
            diff_count += 1

    # Stress test near maximum constraints (n = 100,000) for O(n) and O(n log n)
    large_n = 100_000
    large_lights = [0] * large_n
    large_lights[10_000] = 5_000
    large_lights[90_000] = 5_000
    assert sol.minLights(large_lights) == sol.minLights_intervals(large_lights)

    print(
        f"All {len(common_cases)} common tests (3 approaches), "
        f"{diff_count} differential tests, and n=100,000 stress test passed!"
    )


if __name__ == "__main__":
    _run_tests()
