from __future__ import annotations
from typing import List


class Solution:
    def maxArea_brute(self, height: List[int]) -> int:
        """Approach 1: Check all pairs. Time O(n^2), Space O(1)."""
        n, best = len(height), 0
        for i in range(n):
            for j in range(i + 1, n):
                area = (j - i) * min(height[i], height[j])
                if area > best:
                    best = area
        return best

    def maxArea_prune(self, height: List[int]) -> int:
        """Approach 2: Two pointers skipping lower walls. Time O(n), Space O(1)."""
        l, r, best = 0, len(height) - 1, 0
        while l < r:
            hl, hr = height[l], height[r]
            h = hl if hl < hr else hr
            area = (r - l) * h
            if area > best:
                best = area
            while l < r and height[l] <= h:
                l += 1
            while l < r and height[r] <= h:
                r -= 1
        return best

    def maxArea(self, height: List[int]) -> int:
        """Approach 3: Classic greedy two pointers. Time O(n), Space O(1)."""
        l, r, best = 0, len(height) - 1, 0
        while l < r:
            if height[l] < height[r]:
                best = max(best, (r - l) * height[l])
                l += 1
            else:
                best = max(best, (r - l) * height[r])
                r -= 1
        return best


if __name__ == "__main__":
    sol = Solution()
    for h, exp in (([1,8,6,2,5,4,8,3,7], 49), ([1,1], 1), ([4,3,2,1,4], 16)):
        assert sol.maxArea_brute(h) == exp
        assert sol.maxArea_prune(h) == exp
        assert sol.maxArea(h) == exp
    print("11: all tests passed!")
