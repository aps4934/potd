"""
LeetCode 278: First Bad Version
Difficulty: Easy
Topics: Binary Search, Interactive
Date: 2027-01-01
URL: https://leetcode.com/problems/first-bad-version/

Contains 3 distinct approaches:
1. Brute Force: Linear scan across versions 1..n
2. Better: Jump / block search with step floor(sqrt(n)) + local scan
3. Optimal: Overflow-safe lower-bound binary search
"""

import random
from typing import List, Tuple

# Simulated LeetCode API state for local verification
_BAD_VERSION: int = 1
_API_CALLS: int = 0


def isBadVersion(version: int) -> bool:
    """Simulated LeetCode `isBadVersion(version)` oracle."""
    global _API_CALLS
    _API_CALLS += 1
    return version >= _BAD_VERSION


def _set_bad_version(bad: int) -> None:
    global _BAD_VERSION, _API_CALLS
    _BAD_VERSION = bad
    _API_CALLS = 0


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Linear Version Scan)
    # ------------------------------------------------------------------
    def firstBadVersion_brute_force(self, n: int) -> int:
        """
        Idea:
            Check each version v from 1 to n sequentially and return the
            very first version for which isBadVersion(v) returns True.

        Time Complexity:
            O(n) API calls in the worst case (bad == n).
        Space Complexity:
            O(1) auxiliary space.
        """
        for version in range(1, n + 1):
            if isBadVersion(version):
                return version
        return n

    # ------------------------------------------------------------------
    # Approach 2: Better (Jump / Block Search with step floor(sqrt(n)))
    # ------------------------------------------------------------------
    def firstBadVersion_jump_search(self, n: int) -> int:
        """
        Idea:
            Divide [1..n] into blocks of size step = max(1, int(n ** 0.5)).
            Jump forward by `step` until reaching a bad version or >= n,
            then linearly scan the single block [curr - step + 1 .. min(curr, n)].

        Time Complexity:
            O(sqrt(n)) API calls (at most 2 * sqrt(n) calls).
        Space Complexity:
            O(1) auxiliary space.
        """
        step = max(1, int(n ** 0.5))
        curr = step
        while curr < n and not isBadVersion(curr):
            curr += step
        start = max(1, curr - step + 1)
        end = min(n, curr)
        for version in range(start, end + 1):
            if isBadVersion(version):
                return version
        return n

    # ------------------------------------------------------------------
    # Approach 3: Optimal (Overflow-Safe Binary Search)
    # ------------------------------------------------------------------
    def firstBadVersion(self, n: int) -> int:
        """
        Idea:
            Because all versions after the first bad version are also bad,
            isBadVersion(v) is monotonic: [False, ..., False, True, ..., True].
            Maintain the invariant that the first bad version lies in [lo, hi].
            Test mid = lo + (hi - lo) // 2:
              - If bad, mid could be the answer, so narrow to [lo, mid] (hi = mid).
              - If good, mid and everything before it are good, so narrow to [mid + 1, hi].
            Stop when lo == hi.

        Time Complexity:
            O(log n) API calls (at most 31 calls for n <= 2^31 - 1).
        Space Complexity:
            O(1) auxiliary space.
        """
        lo = 1
        hi = n
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo


def _run_tests() -> None:
    sol = Solution()

    common_cases: List[Tuple[int, int]] = [
        (5, 4),      # Official Example 1
        (1, 1),      # Official Example 2 (minimum n)
        (2, 1),      # n=2, first is bad
        (2, 2),      # n=2, last is bad
        (10, 1),     # bad at start
        (10, 10),    # bad at end
        (15, 7),     # odd n, mid hit
        (100, 63),   # medium n
    ]

    for idx, (n, bad) in enumerate(common_cases):
        _set_bad_version(bad)
        r1 = sol.firstBadVersion_brute_force(n)
        _set_bad_version(bad)
        r2 = sol.firstBadVersion_jump_search(n)
        _set_bad_version(bad)
        r3 = sol.firstBadVersion(n)
        assert r1 == bad, f"Case {idx} brute force failed: got {r1}, expected {bad}"
        assert r2 == bad, f"Case {idx} jump search failed: got {r2}, expected {bad}"
        assert r3 == bad, f"Case {idx} binary search failed: got {r3}, expected {bad}"

    # Differential randomized testing across all 3 approaches
    rng = random.Random(278)
    diff_count = 0
    for n in range(1, 61):
        for _ in range(5):
            bad = rng.randint(1, n)
            _set_bad_version(bad)
            r1 = sol.firstBadVersion_brute_force(n)
            _set_bad_version(bad)
            r2 = sol.firstBadVersion_jump_search(n)
            _set_bad_version(bad)
            r3 = sol.firstBadVersion(n)
            assert r1 == r2 == r3 == bad, (
                f"Differential mismatch on n={n}, bad={bad}: {r1}, {r2}, {r3}"
            )
            diff_count += 1

    # Max-constraint stress tests (n = 2^31 - 1)
    max_n = (1 << 31) - 1
    stress_cases = [1, 2, 1_000_000_007, max_n - 1, max_n]
    max_opt_calls = 0
    for bad in stress_cases:
        _set_bad_version(bad)
        r_jump = sol.firstBadVersion_jump_search(max_n)
        jump_calls = _API_CALLS
        _set_bad_version(bad)
        r_opt = sol.firstBadVersion(max_n)
        opt_calls = _API_CALLS
        max_opt_calls = max(max_opt_calls, opt_calls)
        assert r_jump == bad and r_opt == bad, (
            f"Stress mismatch for bad={bad}: jump={r_jump}, opt={r_opt}"
        )
        assert opt_calls <= 31, f"Too many binary search calls: {opt_calls}"
        assert jump_calls <= 2 * int(max_n ** 0.5) + 2, f"Too many jump calls: {jump_calls}"

    print(
        f"All {len(common_cases)} common tests (3 approaches), "
        f"{diff_count} differential tests (all 3), "
        f"and {len(stress_cases)} max-constraint tests (n={max_n}, max binary calls={max_opt_calls}) passed!"
    )


if __name__ == "__main__":
    _run_tests()
