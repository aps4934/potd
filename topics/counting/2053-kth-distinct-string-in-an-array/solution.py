"""
LeetCode 2053: Kth Distinct String in an Array
Difficulty: Easy
Topics: Array, Hash Table, String, Counting
Date: 2026-12-30
URL: https://leetcode.com/problems/kth-distinct-string-in-an-array/

Contains 3 distinct approaches:
1. Brute Force: Nested pairwise uniqueness scan in original order
2. Better: Sort indexed pairs (string, original_index) to detect adjacent duplicates
3. Optimal: Two-pass hash map frequency counting
"""

from collections import Counter
import random
from typing import Dict, List, Tuple


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (Nested Pairwise Uniqueness Scan)
    # ------------------------------------------------------------------
    def kthDistinct_brute_force(self, arr: List[str], k: int) -> str:
        """
        Idea:
            Iterate through each string `arr[i]` in original array order.
            Check whether `arr[i]` appears at any other index `j != i`.
            If it is unique, decrement `k`; return `arr[i]` once `k == 0`.

        Time Complexity:
            O(n^2 * L) where n = len(arr) and L <= 5 is the max string length.
        Space Complexity:
            O(1) auxiliary space.
        """
        n = len(arr)
        rem = k
        for i in range(n):
            is_distinct = True
            for j in range(n):
                if i != j and arr[i] == arr[j]:
                    is_distinct = False
                    break
            if is_distinct:
                rem -= 1
                if rem == 0:
                    return arr[i]
        return ""

    # ------------------------------------------------------------------
    # Approach 2: Better (Sorting Indexed Pairs to Group Duplicates)
    # ------------------------------------------------------------------
    def kthDistinct_sort(self, arr: List[str], k: int) -> str:
        """
        Idea:
            Pair each string with its original index `(arr[i], i)` and sort
            lexicographically by string. Identical strings become adjacent, so
            we can flag `is_distinct[orig_idx] = True` iff an entry differs from
            both neighbors in the sorted list. Finally, scan `0 .. n - 1` in
            original order and return the k-th distinct string.

        Time Complexity:
            O(n log n * L) due to sorting `n` strings of length up to `L`.
        Space Complexity:
            O(n) for the `(string, index)` pairs and boolean `is_distinct` array.
        """
        n = len(arr)
        indexed: List[Tuple[str, int]] = sorted((s, i) for i, s in enumerate(arr))
        is_distinct: List[bool] = [False] * n

        for idx, (s, orig_i) in enumerate(indexed):
            diff_prev = idx == 0 or indexed[idx - 1][0] != s
            diff_next = idx == n - 1 or indexed[idx + 1][0] != s
            if diff_prev and diff_next:
                is_distinct[orig_i] = True

        rem = k
        for i, flag in enumerate(is_distinct):
            if flag:
                rem -= 1
                if rem == 0:
                    return arr[i]
        return ""

    # ------------------------------------------------------------------
    # Approach 3: Optimal (Two-Pass Hash Map Frequency Counting)
    # ------------------------------------------------------------------
    def kthDistinct(self, arr: List[str], k: int) -> str:
        """
        Idea:
            Pass 1: Count the frequency of every string in `arr` using a hash map.
            Pass 2: Iterate `arr` in its original order; each time `freq[s] == 1`,
            decrement `k` and return `s` as soon as `k == 0`. Return `""` if
            fewer than `k` distinct strings exist.

        Time Complexity:
            O(n * L) average time to hash and scan `n` strings of length up to `L`.
        Space Complexity:
            O(n * L) worst case to store up to `n` distinct strings in `freq`.
        """
        freq: Dict[str, int] = Counter(arr)
        rem = k
        for s in arr:
            if freq[s] == 1:
                rem -= 1
                if rem == 0:
                    return s
        return ""


def _run_tests() -> None:
    sol = Solution()

    common_cases: List[Tuple[List[str], int, str]] = [
        # Official Examples
        (["d", "b", "c", "b", "c", "a"], 2, "a"),
        (["aaa", "aa", "a"], 1, "aaa"),
        (["a", "b", "a"], 3, ""),
        # Edge Cases
        (["only"], 1, "only"),
        (["dup", "dup"], 1, ""),
        (["x", "y", "z"], 3, "z"),
        (["a", "b", "a", "c", "b", "d"], 1, "c"),
        (["a", "b", "a", "c", "b", "d"], 2, "d"),
        (["a", "b", "a", "c", "b", "d"], 3, ""),
        (["aa", "bb", "aa", "cc", "dd", "cc"], 2, "dd"),
    ]

    for idx, (arr, k, expected) in enumerate(common_cases):
        r1 = sol.kthDistinct_brute_force(arr, k)
        r2 = sol.kthDistinct_sort(arr, k)
        r3 = sol.kthDistinct(arr, k)
        assert r1 == expected, f"Case {idx} brute force failed: got {r1!r}, expected {expected!r}"
        assert r2 == expected, f"Case {idx} sort failed: got {r2!r}, expected {expected!r}"
        assert r3 == expected, f"Case {idx} optimal failed: got {r3!r}, expected {expected!r}"

    # Differential randomized testing across all 3 approaches
    rng = random.Random(2053)
    vocab = ["a", "b", "c", "ab", "ba", "xyz", "pq", "rs", "t", "uv"]
    diff_count = 0
    for n in range(1, 35):
        for _ in range(10):
            arr = [rng.choice(vocab) for _ in range(n)]
            k = rng.randint(1, n)
            r1 = sol.kthDistinct_brute_force(arr, k)
            r2 = sol.kthDistinct_sort(arr, k)
            r3 = sol.kthDistinct(arr, k)
            assert r1 == r2 == r3, f"Differential mismatch on {arr}, k={k}: {r1!r}, {r2!r}, {r3!r}"
            diff_count += 1

    # Max-constraint stress test (n = 1000)
    # Indices 0..449 appear twice (i and i + 550); indices 450..549 appear once ("s450".."s549").
    stress_arr = [f"s{i % 550}" for i in range(1000)]
    res_sort = sol.kthDistinct_sort(stress_arr, 50)
    res_opt = sol.kthDistinct(stress_arr, 50)
    assert res_sort == res_opt == "s499", f"Stress mismatch: {res_sort!r} vs {res_opt!r}"

    print(
        f"All {len(common_cases)} common tests (3 approaches), "
        f"{diff_count} differential tests (all 3), "
        f"and n=1000 stress test (result={res_opt!r}) passed!"
    )


if __name__ == "__main__":
    _run_tests()
