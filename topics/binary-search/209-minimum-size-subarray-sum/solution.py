from __future__ import annotations
import bisect
from typing import List


class Solution:
    def minSubArrayLen_brute(self, target: int, nums: List[int]) -> int:
        """Approach 1: Brute force. Time O(n^2), Space O(1)."""
        n, best = len(nums), float("inf")
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s >= target:
                    best = min(best, j - i + 1)
                    break
        return 0 if best == float("inf") else int(best)

    def minSubArrayLen_bsearch(self, target: int, nums: List[int]) -> int:
        """Approach 2: Prefix sum + Binary Search. Time O(n log n), Space O(n)."""
        pref = [0]
        for x in nums:
            pref.append(pref[-1] + x)
        n, best = len(nums), float("inf")
        for i in range(n):
            j = bisect.bisect_left(pref, pref[i] + target, i + 1)
            if j <= n:
                best = min(best, j - i)
        return 0 if best == float("inf") else int(best)

    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        """Approach 3: Optimal O(n) sliding window. Time O(n), Space O(1)."""
        l = s = 0
        best = float("inf")
        for r, x in enumerate(nums):
            s += x
            while s >= target:
                best = min(best, r - l + 1)
                s -= nums[l]
                l += 1
        return 0 if best == float("inf") else int(best)


if __name__ == "__main__":
    sol = Solution()
    for t, a, exp in ((7, [2,3,1,2,4,3], 2), (4, [1,4,4], 1), (11, [1,1,1,1,1], 0)):
        assert sol.minSubArrayLen_brute(t, a) == exp
        assert sol.minSubArrayLen_bsearch(t, a) == exp
        assert sol.minSubArrayLen(t, a) == exp
    print("209: all tests passed!")
