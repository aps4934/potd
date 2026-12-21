from __future__ import annotations
from typing import List


class Solution:
    def longestCommonPrefix_horizontal(self, strs: List[str]) -> str:
        """Approach 1: Horizontal shrinking prefix. Time O(S), Space O(1)."""
        pref = strs[0]
        for s in strs[1:]:
            while not s.startswith(pref):
                pref = pref[:-1]
                if not pref:
                    return ""
        return pref

    def longestCommonPrefix_sort(self, strs: List[str]) -> str:
        """Approach 2: Compare lexicographically min & max strings. Time O(n log n · L), Space O(1)."""
        lo, hi = min(strs), max(strs)
        i = 0
        while i < len(lo) and i < len(hi) and lo[i] == hi[i]:
            i += 1
        return lo[:i]

    def longestCommonPrefix(self, strs: List[str]) -> str:
        """Approach 3: Optimal vertical character scan. Time O(S), Space O(1)."""
        first = strs[0]
        for i, ch in enumerate(first):
            for s in strs[1:]:
                if i >= len(s) or s[i] != ch:
                    return first[:i]
        return first


if __name__ == "__main__":
    sol = Solution()
    for arr, exp in ((["flower","flow","flight"], "fl"), (["dog","racecar","car"], ""), (["a"], "a")):
        assert sol.longestCommonPrefix_horizontal(arr) == exp
        assert sol.longestCommonPrefix_sort(arr) == exp
        assert sol.longestCommonPrefix(arr) == exp
    print("14: all tests passed!")
