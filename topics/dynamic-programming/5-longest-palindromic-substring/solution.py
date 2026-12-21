from __future__ import annotations


class Solution:
    def longestPalindrome_dp(self, s: str) -> str:
        """Approach 1: 2D DP table dp[l][r]. Time O(n^2), Space O(n^2)."""
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        best_l, best_len = 0, 1
        for r in range(n):
            for l in range(r + 1):
                if s[l] == s[r] and (r - l <= 2 or dp[l + 1][r - 1]):
                    dp[l][r] = True
                    if r - l + 1 > best_len:
                        best_l, best_len = l, r - l + 1
        return s[best_l : best_l + best_len]

    def longestPalindrome_expand(self, s: str) -> str:
        """Approach 2: Expand around center. Time O(n^2), Space O(1)."""
        n = len(s)
        best_l, best_len = 0, 1

        def expand(l: int, r: int) -> None:
            nonlocal best_l, best_len
            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 > best_len:
                    best_l, best_len = l, r - l + 1
                l -= 1
                r += 1

        for i in range(n):
            expand(i, i)
            expand(i, i + 1)
        return s[best_l : best_l + best_len]

    def longestPalindrome(self, s: str) -> str:
        """Approach 3: Optimal Manacher's Algorithm. Time O(n), Space O(n)."""
        t = "^#" + "#".join(s) + "#$"
        n = len(t)
        p = [0] * n
        center = right = 0
        for i in range(1, n - 1):
            if i < right:
                p[i] = min(right - i, p[2 * center - i])
            while t[i + 1 + p[i]] == t[i - 1 - p[i]]:
                p[i] += 1
            if i + p[i] > right:
                center, right = i, i + p[i]
        max_len, c_idx = max((p[i], i) for i in range(1, n - 1))
        start = (c_idx - max_len) // 2
        return s[start : start + max_len]


if __name__ == "__main__":
    sol = Solution()
    for s, valids in (("babad", {"bab", "aba"}), ("cbbd", {"bb"}), ("a", {"a"}), ("racecar", {"racecar"})):
        assert sol.longestPalindrome_dp(s) in valids
        assert sol.longestPalindrome_expand(s) in valids
        assert sol.longestPalindrome(s) in valids
    print("5: all tests passed!")
