from __future__ import annotations
import bisect
from typing import List


class Solution:
    def search_recursive(self, nums: List[int], target: int) -> int:
        """Approach 1: Recursive binary search. Time O(log n), Space O(log n)."""
        def bs(lo: int, hi: int) -> int:
            if lo > hi:
                return -1
            mid = lo + (hi - lo) // 2
            if nums[mid] == target:
                return mid
            return bs(mid + 1, hi) if nums[mid] < target else bs(lo, mid - 1)

        return bs(0, len(nums) - 1)

    def search_bisect(self, nums: List[int], target: int) -> int:
        """Approach 2: Standard library bisect_left. Time O(log n), Space O(1)."""
        i = bisect.bisect_left(nums, target)
        return i if i < len(nums) and nums[i] == target else -1

    def search(self, nums: List[int], target: int) -> int:
        """Approach 3: Iterative overflow-safe binary search. Time O(log n), Space O(1)."""
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1


if __name__ == "__main__":
    sol = Solution()
    for a, t, exp in (([-1,0,3,5,9,12], 9, 4), ([-1,0,3,5,9,12], 2, -1), ([5], 5, 0)):
        assert sol.search_recursive(a, t) == exp
        assert sol.search_bisect(a, t) == exp
        assert sol.search(a, t) == exp
    print("704: all tests passed!")
