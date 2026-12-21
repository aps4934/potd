from __future__ import annotations
from typing import List


class Solution:
    def numOfStrings_naive(self, patterns: List[str], word: str) -> int:
        """Approach 1: Manual sliding window match. Time O(P · W · L), Space O(1)."""
        wlen = len(word)
        cnt = 0
        for p in patterns:
            m = len(p)
            for i in range(wlen - m + 1):
                if word[i : i + m] == p:
                    cnt += 1
                    break
        return cnt

    def numOfStrings_kmp(self, patterns: List[str], word: str) -> int:
        """Approach 2: KMP linear-time matcher per pattern. Time O(sum(L) + P · W), Space O(max L)."""
        def contains_kmp(txt: str, pat: str) -> bool:
            m = len(pat)
            lps = [0] * m
            ln = 0
            for i in range(1, m):
                while ln > 0 and pat[i] != pat[ln]:
                    ln = lps[ln - 1]
                if pat[i] == pat[ln]:
                    ln += 1
                    lps[i] = ln
            j = 0
            for ch in txt:
                while j > 0 and ch != pat[j]:
                    j = lps[j - 1]
                if ch == pat[j]:
                    j += 1
                    if j == m:
                        return True
            return False

        return sum(1 for p in patterns if contains_kmp(word, p))

    def numOfStrings(self, patterns: List[str], word: str) -> int:
        """Approach 3: Idiomatic Python built-in `in` (fast C substring scan). Time O(P · W) worst."""
        return sum(1 for p in patterns if p in word)


if __name__ == "__main__":
    sol = Solution()
    cases = [
        (["a", "abc", "bc", "d"], "abc", 3),
        (["a", "b", "c"], "aaaaabbbbb", 2),
        (["a", "a", "a"], "ab", 3),
    ]
    for pats, w, exp in cases:
        assert sol.numOfStrings_naive(pats, w) == exp
        assert sol.numOfStrings_kmp(pats, w) == exp
        assert sol.numOfStrings(pats, w) == exp
    print("1967: all tests passed!")
