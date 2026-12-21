from __future__ import annotations
from typing import List


class Solution:
    def sortColors_count(self, nums: List[int]) -> List[int]:
        """Approach 1: Two-pass counting sort. Time O(n), Space O(1)."""
        a = list(nums)
        cnt = [0, 0, 0]
        for x in a:
            cnt[x] += 1
        idx = 0
        for color in range(3):
            for _ in range(cnt[color]):
                a[idx] = color
                idx += 1
        return a

    def sortColors_builtin(self, nums: List[int]) -> List[int]:
        """Approach 2: Comparison sort (baseline). Time O(n log n), Space O(n)."""
        return sorted(nums)

    def sortColors(self, nums: List[int]) -> List[int]:
        """Approach 3: Optimal one-pass Dutch National Flag. Time O(n), Space O(1)."""
        a = list(nums)
        lo = mid = 0
        hi = len(a) - 1
        while mid <= hi:
            if a[mid] == 0:
                a[lo], a[mid] = a[mid], a[lo]
                lo += 1
                mid += 1
            elif a[mid] == 1:
                mid += 1
            else:
                a[mid], a[hi] = a[hi], a[mid]
                hi -= 1
        return a


if __name__ == "__main__":
    sol = Solution()
    for a, exp in (([2,0,2,1,1,0], [0,0,1,1,2,2]), ([2,0,1], [0,1,2]), ([0], [0])):
        assert sol.sortColors_count(a) == exp
        assert sol.sortColors_builtin(a) == exp
        assert sol.sortColors(a) == exp
    print("75: all tests passed!")
