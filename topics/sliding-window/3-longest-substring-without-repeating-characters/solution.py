from __future__ import annotations


class Solution:
    def lengthOfLongestSubstring_brute(self, s: str) -> int:
        """Approach 1: Brute force. Time O(n^2), Space O(min(n, Σ))."""
        n, best = len(s), 0
        for i in range(n):
            seen = set()
            for j in range(i, n):
                if s[j] in seen:
                    break
                seen.add(s[j])
                best = max(best, j - i + 1)
        return best

    def lengthOfLongestSubstring_set(self, s: str) -> int:
        """Approach 2: Sliding window with set shrink. Time O(n), Space O(min(n, Σ))."""
        seen = set()
        l = best = 0
        for r, ch in enumerate(s):
            while ch in seen:
                seen.remove(s[l])
                l += 1
            seen.add(ch)
            best = max(best, r - l + 1)
        return best

    def lengthOfLongestSubstring(self, s: str) -> int:
        """Approach 3: Optimal last-seen index jump. Time O(n), Space O(min(n, Σ))."""
        last = {}
        l = best = 0
        for r, ch in enumerate(s):
            if ch in last and last[ch] >= l:
                l = last[ch] + 1
            last[ch] = r
            if r - l + 1 > best:
                best = r - l + 1
        return best


if __name__ == "__main__":
    sol = Solution()
    for s, exp in (("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3), ("", 0)):
        assert sol.lengthOfLongestSubstring_brute(s) == exp
        assert sol.lengthOfLongestSubstring_set(s) == exp
        assert sol.lengthOfLongestSubstring(s) == exp
    print("3: all tests passed!")
