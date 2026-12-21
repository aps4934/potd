"""
LeetCode 2060: Check if an Original String Exists Given Two Encoded Strings
Difficulty: Hard
Topics: String, Dynamic Programming
Date: 2026-12-21
URL: https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/

Contains 3 distinct approaches:
1. Brute Force DFS on Tokenized Streams (no memoization)
2. Top-Down Dynamic Programming (memoized DFS on (i, j, diff))
3. Bottom-Up Iterative Dynamic Programming (table of reachable diff sets)
"""

from __future__ import annotations

from functools import lru_cache
from typing import List, Set, Tuple, Union

Token = Union[str, Tuple[int, ...]]


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force DFS on Tokenized Streams (No Memoization)
    # ------------------------------------------------------------------
    def possiblyEquals_brute_force(self, s1: str, s2: str) -> bool:
        """
        Idea:
            Split each encoded string into alternating tokens:
              - a single lowercase letter (str)
              - a tuple of all possible integer sums for a run of 1..3 digits
                (e.g., "123" -> (6, 15, 24, 123))
            Then run plain backtracking DFS tracking (i, j, diff), where:
              diff = (expanded length consumed from s1) - (expanded length consumed from s2)

        Time Complexity:
            Exponential in the worst case due to overlapping subproblems
            and up to 4 branches per 3-digit run.
        Space Complexity:
            O(n + m) recursion depth and token storage.
        """

        def digit_sums(num_str: str) -> Tuple[int, ...]:
            results: Set[int] = set()
            length = len(num_str)

            def split_num(idx: int, total: int) -> None:
                if idx == length:
                    results.add(total)
                    return
                val = 0
                for end in range(idx, length):
                    val = val * 10 + int(num_str[end])
                    split_num(end + 1, total + val)

            split_num(0, 0)
            return tuple(sorted(results))

        def tokenize(s: str) -> List[Token]:
            tokens: List[Token] = []
            i = 0
            n = len(s)
            while i < n:
                if s[i].isalpha():
                    tokens.append(s[i])
                    i += 1
                else:
                    j = i
                    while j < n and s[j].isdigit():
                        j += 1
                    tokens.append(digit_sums(s[i:j]))
                    i = j
            return tokens

        t1 = tokenize(s1)
        t2 = tokenize(s2)
        n1, n2 = len(t1), len(t2)

        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if diff == 0:
                if i < n1 and j < n2 and isinstance(t1[i], str) and isinstance(t2[j], str):
                    return t1[i] == t2[j] and dfs(i + 1, j + 1, 0)
                if i < n1 and isinstance(t1[i], tuple):
                    return any(dfs(i + 1, j, val) for val in t1[i])
                if j < n2 and isinstance(t2[j], tuple):
                    return any(dfs(i, j + 1, -val) for val in t2[j])
                return False

            if diff > 0:
                if j == n2:
                    return False
                if isinstance(t2[j], str):
                    return dfs(i, j + 1, diff - 1)
                return any(dfs(i, j + 1, diff - val) for val in t2[j])

            # diff < 0
            if i == n1:
                return False
            if isinstance(t1[i], str):
                return dfs(i + 1, j, diff + 1)
            return any(dfs(i + 1, j, diff + val) for val in t1[i])

        return dfs(0, 0, 0)

    # ------------------------------------------------------------------
    # Approach 2: Top-Down DP (Memoized DFS on (i, j, diff))
    # ------------------------------------------------------------------
    def possiblyEquals_memo(self, s1: str, s2: str) -> bool:
        """
        Idea:
            Memoize the state (i, j, diff) directly on raw string indices.
            Always advance whichever side is currently behind:
              - diff > 0: s1 is ahead by `diff` wildcard chars -> advance j
              - diff < 0: s2 is ahead by `-diff` wildcard chars -> advance i
              - diff == 0: match letters if both are alpha, else expand digits on one side

            Invariant: Because there are at most 3 consecutive digits (max value 999),
            starting from diff <= 0 and adding <= 999 keeps diff <= 999; symmetrically
            diff >= -999. Thus |diff| <= 999 always holds.

        Time Complexity:
            O(n * m * D) where D <= 1999 is the range of `diff` (up to 3 transitions per digit run).
        Space Complexity:
            O(n * m * D) for the memoization table and O(n + m) call stack.
        """
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            # When diff == 0 and both point to letters, they must match.
            if diff == 0 and i < n and j < m and s1[i].isalpha() and s2[j].isalpha():
                return s1[i] == s2[j] and dp(i + 1, j + 1, 0)

            # Expand s1 when s1 is behind (diff < 0) or tied on a digit run.
            if diff < 0 or (diff == 0 and i < n and s1[i].isdigit()):
                if i == n:
                    return False
                if s1[i].isalpha():
                    return dp(i + 1, j, diff + 1)
                val = 0
                for k in range(i, min(n, i + 3)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dp(k + 1, j, diff + val):
                        return True
                return False

            # Otherwise expand s2 (diff > 0, or diff == 0 with s2[j] a digit).
            if j == m:
                return False
            if s2[j].isalpha():
                return dp(i, j + 1, diff - 1)
            val = 0
            for k in range(j, min(m, j + 3)):
                if not s2[k].isdigit():
                    break
                val = val * 10 + int(s2[k])
                if dp(i, k + 1, diff - val):
                    return True
            return False

        return dp(0, 0, 0)

    # ------------------------------------------------------------------
    # Approach 3: Bottom-Up Iterative DP (Reachable Diff Sets)
    # ------------------------------------------------------------------
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        """
        Idea:
            Every transition strictly increases (i + j), so standard nested loops
            i in 0..n and j in 0..m form a valid topological order.
            Maintain dp[i][j] = set of all reachable wildcard offsets `diff`
            after consuming prefixes s1[:i] and s2[:j].
            Start with dp[0][0] = {0} and return (0 in dp[n][m]).

            Only reachable `diff` values are stored in each set, so in practice
            this avoids visiting unreachable states and eliminates recursion overhead.

        Time Complexity:
            O(n * m * D) where D <= 1999 in the theoretical worst case, typically much smaller.
        Space Complexity:
            O(n * m * D) worst case for reachable diff sets (can be compressed to O(m * D)
            if needed, keeping only active rows).
        """
        n, m = len(s1), len(s2)

        def digit_prefixes(s: str, start: int) -> List[Tuple[int, int]]:
            """Return list of (next_index, integer_value) for consecutive digit prefixes."""
            res: List[Tuple[int, int]] = []
            val = 0
            for k in range(start, min(len(s), start + 3)):
                if not s[k].isdigit():
                    break
                val = val * 10 + int(s[k])
                res.append((k + 1, val))
            return res

        # Precompute digit prefixes so transitions are fast.
        s1_digits = [digit_prefixes(s1, i) if s1[i].isdigit() else [] for i in range(n)]
        s2_digits = [digit_prefixes(s2, j) if s2[j].isdigit() else [] for j in range(m)]

        dp: List[List[Set[int]]] = [[set() for _ in range(m + 1)] for _ in range(n + 1)]
        dp[0][0].add(0)

        for i in range(n + 1):
            for j in range(m + 1):
                if not dp[i][j]:
                    continue
                for diff in dp[i][j]:
                    if diff == 0:
                        if i < n and j < m and s1[i].isalpha() and s2[j].isalpha():
                            if s1[i] == s2[j]:
                                dp[i + 1][j + 1].add(0)
                        elif i < n and s1[i].isdigit():
                            for nxt, val in s1_digits[i]:
                                dp[nxt][j].add(val)
                        elif j < m and s2[j].isdigit():
                            for nxt, val in s2_digits[j]:
                                dp[i][nxt].add(-val)
                    elif diff > 0:
                        if j < m:
                            if s2[j].isalpha():
                                dp[i][j + 1].add(diff - 1)
                            else:
                                for nxt, val in s2_digits[j]:
                                    dp[i][nxt].add(diff - val)
                    else:  # diff < 0
                        if i < n:
                            if s1[i].isalpha():
                                dp[i + 1][j].add(diff + 1)
                            else:
                                for nxt, val in s1_digits[i]:
                                    dp[nxt][j].add(diff + val)

        return 0 in dp[n][m]


def _run_tests() -> None:
    sol = Solution()

    # Standard cases tested across all 3 approaches.
    common_cases = [
        ("internationalization", "i18n", True),
        ("l123e", "44", True),
        ("a5b", "c5b", False),
        ("ab", "a2", False),
        ("1", "a", True),
        ("a", "b", False),
        ("123", "6", True),      # 1 + 2 + 3 == 6
        ("123", "15", True),     # 12 + 3 == 15
        ("123", "24", True),     # 1 + 23 == 24
        ("123", "123", True),
        ("123", "5", False),
        ("a1b2c", "a1b2c", True),
        ("999", "999", True),
        ("a999b", "a999c", False),
        ("112s", "g841", True),  # Both can expand to length 14 ("g" + 12 chars + "s")
    ]

    for idx, (s1, s2, expected) in enumerate(common_cases, start=1):
        r1 = sol.possiblyEquals_brute_force(s1, s2)
        r2 = sol.possiblyEquals_memo(s1, s2)
        r3 = sol.possiblyEquals(s1, s2)
        assert r1 == expected, f"Case {idx} ({s1!r}, {s2!r}) brute force: got {r1}, expected {expected}"
        assert r2 == expected, f"Case {idx} ({s1!r}, {s2!r}) memo: got {r2}, expected {expected}"
        assert r3 == expected, f"Case {idx} ({s1!r}, {s2!r}) bottom-up: got {r3}, expected {expected}"

    # Larger stress cases (run on DP approaches 2 & 3 where exponential DFS would be slow).
    stress_cases = [
        ("v375v736v443v897v633v527v781v121v317", "475v899v753v784v438v415v431v216v968", False),
        ("a999b999c999d999e", "1a998b999c999d999", False),
        ("a999b999c999", "a999b999c999", True),
        ("12a34b56c78d99e", "3a7b11c15d18e", True),
        ("12a34b56c78d99e", "12a34b56c78d18e", True),
        ("123a123", "1a123a1a2", True),  # Both expand to length 13 with 'a' at 1,6,8,10
        ("x" + "9" * 3 + "y" + "9" * 3 + "z", "x" + "999" + "y" + "999" + "z", True),
    ]

    for idx, (s1, s2, expected) in enumerate(stress_cases, start=1):
        r2 = sol.possiblyEquals_memo(s1, s2)
        r3 = sol.possiblyEquals(s1, s2)
        assert r2 == expected, f"Stress {idx} ({s1!r}, {s2!r}) memo: got {r2}, expected {expected}"
        assert r3 == expected, f"Stress {idx} ({s1!r}, {s2!r}) bottom-up: got {r3}, expected {expected}"

    print(f"All {len(common_cases)} common tests (3 approaches) and {len(stress_cases)} stress tests (2 DP approaches) passed!")


if __name__ == "__main__":
    _run_tests()
