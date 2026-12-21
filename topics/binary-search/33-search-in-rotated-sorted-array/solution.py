from __future__ import annotations
from typing import List


class Solution:
    def search_linear(self, nums: List[int], target: int) -> int:
        """Approach 1: Linear scan. Time O(n), Space O(1)."""
        for i, x in enumerate(nums):
            if x == target:
                return i
        return -1

    def search_pivot(self, nums: List[int], target: int) -> int:
        """Approach 2: Find rotation pivot, then binary search. Time O(log n), Space O(1)."""
        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        piv = lo
        if target >= nums[piv] and target <= nums[n - 1]:
            l, r = piv, n - 1
        else:
            l, r = 0, piv - 1
        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                return m
            if nums[m] < target:
                l = m + 1
            else:
                r = m - 1
        return -1

    def search(self, nums: List[int], target: int) -> int:
        """Approach 3: Optimal single-pass binary search. Time O(log n), Space O(1)."""
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            if nums[mid] == target:
                return mid
            if nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1


if __name__ == "__main__":
    sol = Solution()
    for a, t, exp in (([4,5,6,7,0,1,2], 0, 4), ([4,5,6,7,0,1,2], 3, -1), ([1], 0, -1)):
        assert sol.search_linear(a, t) == exp
        assert sol.search_pivot(a, t) == exp
        assert sol.search(a, t) == exp
    print("33: all tests passed!")
