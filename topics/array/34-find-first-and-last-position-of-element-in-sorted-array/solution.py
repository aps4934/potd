from __future__ import annotations
import bisect
from typing import List


class Solution:
    def searchRange_linear(self, nums: List[int], target: int) -> List[int]:
        """Approach 1: Linear scan. Time O(n), Space O(1)."""
        first = last = -1
        for i, x in enumerate(nums):
            if x == target:
                if first == -1:
                    first = i
                last = i
        return [first, last]

    def searchRange_bisect(self, nums: List[int], target: int) -> List[int]:
        """Approach 2: bisect_left + bisect_right. Time O(log n), Space O(1)."""
        l = bisect.bisect_left(nums, target)
        if l == len(nums) or nums[l] != target:
            return [-1, -1]
        r = bisect.bisect_right(nums, target) - 1
        return [l, r]

    def searchRange(self, nums: List[int], target: int) -> List[int]:
        """Approach 3: Custom lower_bound binary search. Time O(log n), Space O(1)."""
        def lb(val: int) -> int:
            lo, hi = 0, len(nums)
            while lo < hi:
                mid = lo + (hi - lo) // 2
                if nums[mid] < val:
                    lo = mid + 1
                else:
                    hi = mid
            return lo

        l = lb(target)
        if l == len(nums) or nums[l] != target:
            return [-1, -1]
        return [l, lb(target + 1) - 1]


if __name__ == "__main__":
    sol = Solution()
    for a, t, exp in (([5,7,7,8,8,10], 8, [3,4]), ([5,7,7,8,8,10], 6, [-1,-1]), ([], 0, [-1,-1])):
        assert sol.searchRange_linear(a, t) == exp
        assert sol.searchRange_bisect(a, t) == exp
        assert sol.searchRange(a, t) == exp
    print("34: all tests passed!")
