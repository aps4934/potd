from __future__ import annotations


class Solution:
    def numberOfSubstrings_brute(self, s: str) -> int:
        """Approach 1: Brute force. Time O(n^2), Space O(1)."""
        n = len(s)
        ans = 0
        for i in range(n):
            mask = 0
            for j in range(i, n):
                mask |= 1 << (ord(s[j]) - 97)
                if mask == 7:
                    ans += n - j
                    break
        return ans

    def numberOfSubstrings_window(self, s: str) -> int:
        """Approach 2: Sliding window [l..r]. Time O(n), Space O(1)."""
        cnt = [0, 0, 0]
        l = ans = 0
        n = len(s)
        for r, ch in enumerate(s):
            cnt[ord(ch) - 97] += 1
            while cnt[0] and cnt[1] and cnt[2]:
                ans += n - r
                cnt[ord(s[l]) - 97] -= 1
                l += 1
        return ans

    def numberOfSubstrings(self, s: str) -> int:
        """Approach 3: Optimal last-seen index tracker. Time O(n), Space O(1)."""
        last = [-1, -1, -1]
        ans = 0
        for i, ch in enumerate(s):
            last[ord(ch) - 97] = i
            ans += 1 + min(last)
        return ans


if __name__ == "__main__":
    sol = Solution()
    for s, exp in (("abcabc", 10), ("aaacb", 3), ("abc", 1), ("aaa", 0)):
        assert sol.numberOfSubstrings_brute(s) == exp
        assert sol.numberOfSubstrings_window(s) == exp
        assert sol.numberOfSubstrings(s) == exp
    print("1358: all tests passed!")
