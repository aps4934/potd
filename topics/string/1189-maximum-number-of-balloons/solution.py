from __future__ import annotations
from collections import Counter


class Solution:
    def maxNumberOfBalloons_sim(self, text: str) -> int:
        """Approach 1: Repeatedly consume 'balloon'. Time O(n), Space O(1)."""
        cnt = Counter(text)
        ans = 0
        while True:
            for ch in "balloon":
                if cnt[ch] <= 0:
                    return ans
                cnt[ch] -= 1
            ans += 1

    def maxNumberOfBalloons_counter(self, text: str) -> int:
        """Approach 2: Counter bottleneck ratio. Time O(n), Space O(1)."""
        cnt = Counter(text)
        need = Counter("balloon")
        return min(cnt[ch] // req for ch, req in need.items())

    def maxNumberOfBalloons(self, text: str) -> int:
        """Approach 3: Direct 5-bucket formula. Time O(n), Space O(1)."""
        b = a = l = o = n = 0
        for ch in text:
            if ch == "b": b += 1
            elif ch == "a": a += 1
            elif ch == "l": l += 1
            elif ch == "o": o += 1
            elif ch == "n": n += 1
        return min(b, a, l // 2, o // 2, n)


if __name__ == "__main__":
    sol = Solution()
    for s, exp in (("nlaebolko", 1), ("loonbalxballpoon", 2), ("leetcode", 0)):
        assert sol.maxNumberOfBalloons_sim(s) == exp
        assert sol.maxNumberOfBalloons_counter(s) == exp
        assert sol.maxNumberOfBalloons(s) == exp
    print("1189: all tests passed!")
