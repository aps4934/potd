"""
LeetCode 1796: Second Largest Digit in a String
Difficulty: Easy
Topics: Hash Table, String
Date: 2027-01-02
URL: https://leetcode.com/problems/second-largest-digit-in-a-string/

Contains 3 distinct approaches:
1. Brute Force: Collect all digits into a list, sort descending, find first strictly smaller than max
2. Better: Record distinct digits in a hash set and scan 9 down to 0 for the 2nd hit
3. Optimal: Single-pass two-variable state tracking (first, second) with O(1) space
"""

import random
import string
from typing import List, Set


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Collect All Digits + Sort Descending)
    # ------------------------------------------------------------------
    def secondHighest_brute_force(self, s: str) -> int:
        """
        Idea:
            Extract every numeric digit character into a list, sort the list
            in descending order, and return the first element strictly smaller
            than the maximum (digits[0]).

        Time Complexity:
            O(n log n) worst case when all n characters are digits.
        Space Complexity:
            O(n) auxiliary space for the collected digits list.
        """
        digits: List[int] = [int(ch) for ch in s if "0" <= ch <= "9"]
        if len(digits) < 2:
            return -1
        digits.sort(reverse=True)
        largest = digits[0]
        for d in digits[1:]:
            if d < largest:
                return d
        return -1

    # ------------------------------------------------------------------
    # Approach 2: Better (Hash Set of Distinct Digits + 9..0 Scan)
    # ------------------------------------------------------------------
    def secondHighest_hash_set(self, s: str) -> int:
        """
        Idea:
            Insert all numeric digits from `s` into a hash set (automatically
            deduplicating them; at most 10 entries). Then iterate `d` from 9
            down to 0 and return the second digit present in the set.

        Time Complexity:
            O(n) — one pass over `s` plus at most 10 constant checks.
        Space Complexity:
            O(1) auxiliary space (set holds at most 10 distinct digits).
        """
        seen: Set[int] = set()
        for ch in s:
            if "0" <= ch <= "9":
                seen.add(ord(ch) - ord("0"))

        hits = 0
        for d in range(9, -1, -1):
            if d in seen:
                hits += 1
                if hits == 2:
                    return d
        return -1

    # ------------------------------------------------------------------
    # Approach 3: Optimal (Single-Pass Two-Variable Tracking)
    # ------------------------------------------------------------------
    def secondHighest(self, s: str) -> int:
        """
        Idea:
            Maintain the largest distinct digit `first` and second largest
            distinct digit `second`, both initialized to -1. For each digit `d`:
              - If d > first: demote `first` to `second` and set `first = d`.
              - Else if second < d < first: update `second = d`.
            Equal digits (`d == first` or `d <= second`) leave state unchanged,
            preserving strict distinctness in a single O(1)-space pass.

        Time Complexity:
            O(n) single pass over `s`.
        Space Complexity:
            O(1) auxiliary space (two integer registers).
        """
        first = -1
        second = -1
        for ch in s:
            if "0" <= ch <= "9":
                d = ord(ch) - ord("0")
                if d > first:
                    second = first
                    first = d
                elif second < d < first:
                    second = d
        return second


def _run_tests() -> None:
    sol = Solution()

    common_cases = [
        ("dfa12321afd", 2),   # Official Example 1
        ("abc1111", -1),      # Official Example 2 (only one distinct digit)
        ("abc", -1),          # No digits at all
        ("0", -1),            # Minimum length 1, single digit
        ("z", -1),            # Minimum length 1, single letter
        ("09", 0),            # Two digits including 0 and 9
        ("90", 0),            # Reverse order of 0 and 9
        ("ck077", 0),         # Duplicate max digit '7' with '0'
        ("sjhtz8344", 4),     # Duplicate second-largest digit '4'
        ("xyz9876543210", 8), # All 10 digits descending
        ("0123456789", 8),    # All 10 digits ascending
        ("a0b0c0", -1),       # Repeated zero only
    ]

    for idx, (s, expected) in enumerate(common_cases):
        r1 = sol.secondHighest_brute_force(s)
        r2 = sol.secondHighest_hash_set(s)
        r3 = sol.secondHighest(s)
        assert r1 == expected, f"Case {idx} brute force failed on {s!r}: got {r1}, expected {expected}"
        assert r2 == expected, f"Case {idx} hash set failed on {s!r}: got {r2}, expected {expected}"
        assert r3 == expected, f"Case {idx} optimal failed on {s!r}: got {r3}, expected {expected}"

    # Differential randomized testing across all 3 approaches
    rng = random.Random(1796)
    alphabet = string.ascii_lowercase + string.digits
    diff_count = 0
    for length in range(1, 80):
        for _ in range(5):
            # Mix general alphanumeric, digit-heavy, and letter-heavy inputs
            if diff_count % 3 == 0:
                pool = string.ascii_lowercase + "012"
            elif diff_count % 3 == 1:
                pool = string.digits
            else:
                pool = alphabet
            s = "".join(rng.choice(pool) for _ in range(length))
            r1 = sol.secondHighest_brute_force(s)
            r2 = sol.secondHighest_hash_set(s)
            r3 = sol.secondHighest(s)
            assert r1 == r2 == r3, f"Differential mismatch on {s!r}: {r1}, {r2}, {r3}"
            diff_count += 1

    # Max-constraint stress tests (n = 500)
    stress_cases = [
        ("a" * 500, -1),
        ("5" * 500, -1),
        ("a" * 498 + "09", 0),
        ("0123456789" * 50, 8),
        ("z" * 250 + "8" * 249 + "9", 8),
    ]
    for s, expected in stress_cases:
        assert len(s) == 500
        assert sol.secondHighest_brute_force(s) == expected
        assert sol.secondHighest_hash_set(s) == expected
        assert sol.secondHighest(s) == expected

    print(
        f"All {len(common_cases)} common tests (3 approaches), "
        f"{diff_count} differential tests (all 3), "
        f"and {len(stress_cases)} max-constraint tests (n=500) passed!"
    )


if __name__ == "__main__":
    _run_tests()
