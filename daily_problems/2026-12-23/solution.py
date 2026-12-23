"""
LeetCode 2262: Total Appeal of A String
Difficulty: Hard
Topics: Hash Table, String, Dynamic Programming
Date: 2026-12-23
URL: https://leetcode.com/problems/total-appeal-of-a-string/

Contains 3 distinct approaches:
1. Brute Force: Enumerate all substrings with a 26-bit seen mask
2. Better: Hash Table of character occurrence indices + complementary gap counting
3. Optimal: 1D Rolling DP with fixed-26 last-seen index array (O(n) time, O(1) space)
"""

from collections import defaultdict
from typing import Dict, List


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Substring Enumeration + 26-Bit Mask)
    # ------------------------------------------------------------------
    def appealSum_brute_force(self, s: str) -> int:
        """
        Idea:
            Iterate over every starting index `i` and extend the right endpoint `j`
            from `i` to `n - 1`. Maintain a 26-bit integer `seen_mask` and a running
            `distinct` count for substring `s[i..j]`. Whenever `s[j]` has not been
            seen in `s[i..j-1]`, set its bit and increment `distinct`. Accumulate
            `distinct` into `total`.

        Time Complexity:
            O(n^2), where n = len(s), as there are n * (n + 1) / 2 substrings.
        Space Complexity:
            O(1) auxiliary space (only a 26-bit integer mask).
        """
        n = len(s)
        total = 0
        for i in range(n):
            seen_mask = 0
            distinct = 0
            for j in range(i, n):
                bit = 1 << (ord(s[j]) - 97)
                if not (seen_mask & bit):
                    seen_mask |= bit
                    distinct += 1
                total += distinct
        return total

    # ------------------------------------------------------------------
    # Approach 2: Better (Hash Table + Complementary Gap Counting)
    # ------------------------------------------------------------------
    def appealSum_hashing(self, s: str) -> int:
        """
        Idea:
            Transpose the sum from substrings to characters: a character `c` adds +1
            to every substring that contains `c` at least once.
            Collect all indices where each present character `c` occurs into a hash
            table `positions[c]`. Out of all `total_substrings = n * (n + 1) // 2`,
            any substring NOT containing `c` must lie strictly inside one of the
            gaps between consecutive occurrences of `c` (plus before the first and
            after the last). Summing `total_substrings - gap_substrings` over every
            distinct character yields the exact total appeal.

        Time Complexity:
            O(n), where n = len(s). Each index is stored and visited once.
        Space Complexity:
            O(n) for storing occurrence index lists in the hash table.
        """
        n = len(s)
        positions: Dict[str, List[int]] = defaultdict(list)
        for idx, ch in enumerate(s):
            positions[ch].append(idx)

        total_substrings = n * (n + 1) // 2
        total_appeal = 0

        for idxs in positions.values():
            without_char = 0
            prev = -1
            for pos in idxs:
                gap = pos - prev - 1
                without_char += gap * (gap + 1) // 2
                prev = pos
            tail_gap = n - prev - 1
            without_char += tail_gap * (tail_gap + 1) // 2
            total_appeal += total_substrings - without_char

        return total_appeal

    # ------------------------------------------------------------------
    # Approach 3: Optimal (1D Rolling DP + Fixed-26 Last-Seen Array)
    # ------------------------------------------------------------------
    def appealSum(self, s: str) -> int:
        """
        Idea:
            Let `curr_dp` be the sum of appeals of all substrings ending at index `i`.
            When extending all substrings ending at `i - 1` by `s[i]` (and adding the
            single-character substring `s[i..i]`):
            - Substrings starting at `l <= last_seen[c]` already contain `c`, so
              their appeal increases by 0.
            - Substrings starting at `last_seen[c] < l <= i` do NOT contain `c` yet,
              so each gains +1 appeal. There are `i - last_seen[c]` such starts.

            Hence `curr_dp` transitions in O(1) via:
                curr_dp += i - last_seen[c]
                total += curr_dp
                last_seen[c] = i

        Time Complexity:
            O(n), single pass over `s`.
        Space Complexity:
            O(Sigma) = O(1) auxiliary space for the 26-element `last_seen` array.
        """
        last_seen = [-1] * 26
        curr_dp = 0
        total = 0

        for i, ch in enumerate(s):
            code = ord(ch) - 97
            curr_dp += i - last_seen[code]
            total += curr_dp
            last_seen[code] = i

        return total


def _run_tests() -> None:
    sol = Solution()

    common_cases = [
        ("abbca", 28),
        ("code", 20),
        ("a", 1),
        ("aa", 3),
        ("aaaa", 10),
        ("ab", 4),
        ("aba", 9),
        ("abc", 10),
        ("abba", 15),
        ("mississippi", 148),
        ("abcdefghijklmnopqrstuvwxyz", 3276),
        ("zzzyyxw", 56),
        ("abacabad", 86),
    ]

    for s, expected in common_cases:
        res_bf = sol.appealSum_brute_force(s)
        res_hash = sol.appealSum_hashing(s)
        res_opt = sol.appealSum(s)
        assert res_bf == expected, f"Brute force failed on {s!r}: got {res_bf}, expected {expected}"
        assert res_hash == expected, f"Hashing failed on {s!r}: got {res_hash}, expected {expected}"
        assert res_opt == expected, f"Optimal failed on {s!r}: got {res_opt}, expected {expected}"

    # Larger stress tests verifying O(n) consistency and 64-bit scale.
    stress_cases = [
        ("a" * 5000, 5000 * 5001 // 2),
        ("ab" * 2500, 25000000),
        ("abcdefghijklmnopqrstuvwxyz" * 400, 1402837800),
    ]
    for s, expected in stress_cases:
        res_hash = sol.appealSum_hashing(s)
        res_opt = sol.appealSum(s)
        assert res_hash == expected, f"Hashing stress failed: got {res_hash}, expected {expected}"
        assert res_opt == expected, f"Optimal stress failed: got {res_opt}, expected {expected}"

    # Cross-check O(n^2) vs O(n) on deterministic pseudo-random strings up to length 200.
    seed = 42
    for length in (15, 50, 120):
        chars: List[str] = []
        for _ in range(length):
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            chars.append(chr(97 + (seed % 7)))
        test_str = "".join(chars)
        expected = sol.appealSum_brute_force(test_str)
        assert sol.appealSum_hashing(test_str) == expected
        assert sol.appealSum(test_str) == expected

    print(
        f"All {len(common_cases)} common tests (3 approaches), "
        f"{len(stress_cases)} stress tests, and 3 differential tests passed!"
    )


if __name__ == "__main__":
    _run_tests()
