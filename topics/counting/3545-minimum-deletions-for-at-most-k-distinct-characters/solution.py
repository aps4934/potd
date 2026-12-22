"""
LeetCode 3545: Minimum Deletions for At Most K Distinct Characters
Difficulty: Easy
Topics: Hash Table, String, Greedy, Sorting, Counting
Date: 2026-12-22
URL: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

Contains 3 distinct approaches:
1. Brute Force Subset Bitmask Enumeration over distinct characters
2. Better: Hash Table (Counter) + Greedy Ascending Sort
3. Optimal: Fixed-26 Counting Array + Frequency Bucket Sweep (Linear Time)
"""

from __future__ import annotations

from collections import Counter
from typing import List


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Subset Bitmask Enumeration)
    # ------------------------------------------------------------------
    def minDeletion_brute_force(self, s: str, k: int) -> int:
        """
        Idea:
            Suppose `s` has `d` distinct characters with frequencies `freqs[0..d-1]`.
            If `d <= k`, zero deletions are needed. Otherwise, enumerate every subset
            of distinct characters to KEEP via a bitmask `mask` in [0, 2^d).
            Any subset with at most `k` distinct characters (popcount <= k) is valid,
            and its deletion cost is `len(s) - sum(kept frequencies)`.

        Time Complexity:
            O(n + 2^d * d), where n = len(s) and d <= min(n, 26) is the number of
            distinct characters (at most 2^16 = 65,536 masks under constraints n <= 16).
        Space Complexity:
            O(d) to store distinct character frequencies.
        """
        freqs: List[int] = list(Counter(s).values())
        d = len(freqs)
        if d <= k:
            return 0

        total = len(s)
        best_keep = 0

        for mask in range(1 << d):
            kept_distinct = 0
            kept = 0
            for i in range(d):
                if (mask >> i) & 1:
                    kept_distinct += 1
                    if kept_distinct > k:
                        break
                    kept += freqs[i]
            if kept_distinct <= k and kept > best_keep:
                best_keep = kept

        return total - best_keep

    # ------------------------------------------------------------------
    # Approach 2: Better (Hash Table + Greedy Sorting)
    # ------------------------------------------------------------------
    def minDeletion_sorting(self, s: str, k: int) -> int:
        """
        Idea:
            Count character frequencies with a hash map (`Counter(s)`).
            Let `d` be the number of distinct characters. If `d <= k`, return 0.
            Otherwise, we must completely eliminate `d - k` distinct characters.
            By a greedy exchange argument, deleting the `d - k` characters with the
            smallest frequencies minimizes total deletions.

        Time Complexity:
            O(n + d log d), where n = len(s) and d <= min(n, 26).
        Space Complexity:
            O(d) for the hash table and sorted frequency list.
        """
        counts = sorted(Counter(s).values())
        excess = len(counts) - k
        if excess <= 0:
            return 0
        return sum(counts[:excess])

    # ------------------------------------------------------------------
    # Approach 3: Optimal (Fixed-26 Counting + Frequency Bucket Sweep)
    # ------------------------------------------------------------------
    def minDeletion(self, s: str, k: int) -> int:
        """
        Idea:
            Since `s` contains only lowercase English letters `'a'..'z'`, replace the
            hash table with a fixed 26-element array `freq[26]`.
            Every non-zero frequency lies in `[1, n]`, so instead of comparison
            sorting (`O(d log d)`), count how many distinct characters have each
            frequency in `buckets[1..n]`. Sweep frequencies from `1` to `n` and
            greedily remove `d - k` excess character classes in strictly linear time.

        Time Complexity:
            O(n + Sigma), where n = len(s) and Sigma = 26.
        Space Complexity:
            O(n + Sigma) for the 26-letter frequency array and `n + 1` buckets.
        """
        n = len(s)
        freq = [0] * 26
        distinct = 0
        for ch in s:
            idx = ord(ch) - 97
            if freq[idx] == 0:
                distinct += 1
            freq[idx] += 1

        excess = distinct - k
        if excess <= 0:
            return 0

        buckets = [0] * (n + 1)
        for f in freq:
            if f > 0:
                buckets[f] += 1

        deletions = 0
        for f in range(1, n + 1):
            cnt = buckets[f]
            if cnt == 0:
                continue
            take = cnt if cnt < excess else excess
            deletions += take * f
            excess -= take
            if excess == 0:
                break

        return deletions


def _run_tests() -> None:
    sol = Solution()

    common_cases = [
        ("abc", 2, 1),
        ("aabb", 2, 0),
        ("yyyzz", 1, 2),
        ("a", 1, 0),
        ("aaaa", 1, 0),
        ("abcdef", 1, 5),
        ("abcdef", 6, 0),
        ("abcdef", 10, 0),
        ("aaabbc", 2, 1),
        ("abacabad", 2, 2),
        ("zzzyyxw", 2, 2),
        ("abcdefghijklmnop", 3, 13),
        ("aabbccddeeffgghh", 4, 8),
        ("mississippi", 2, 3),
    ]

    for s, k, expected in common_cases:
        res_bf = sol.minDeletion_brute_force(s, k)
        res_sort = sol.minDeletion_sorting(s, k)
        res_opt = sol.minDeletion(s, k)
        assert res_bf == expected, f"Brute force failed on ({s!r}, {k}): got {res_bf}, expected {expected}"
        assert res_sort == expected, f"Sorting failed on ({s!r}, {k}): got {res_sort}, expected {expected}"
        assert res_opt == expected, f"Optimal failed on ({s!r}, {k}): got {res_opt}, expected {expected}"

    # Larger stress tests verifying consistency between sorting & counting approaches.
    stress_cases = [
        ("a" * 500 + "b" * 300 + "c" * 200 + "d" * 100 + "e" * 50, 2, 350),
        ("abcdefghijklmnopqrstuvwxyz" * 20, 5, 420),
        ("z" * 1000, 1, 0),
    ]
    for s, k, expected in stress_cases:
        assert sol.minDeletion_sorting(s, k) == expected
        assert sol.minDeletion(s, k) == expected

    print(
        f"All {len(common_cases)} common tests (3 approaches) and "
        f"{len(stress_cases)} stress tests (2 fast approaches) passed!"
    )


if __name__ == "__main__":
    _run_tests()
