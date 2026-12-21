from __future__ import annotations
from typing import List


class Solution:
    def twoSum_brute(self, nums: List[int], target: int) -> List[int]:
        """Approach 1: Pairwise check. Time O(n^2), Space O(1)."""
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []

    def twoSum_sort(self, nums: List[int], target: int) -> List[int]:
        """Approach 2: Sort (val, idx) + two pointers. Time O(n log n), Space O(n)."""
        arr = sorted((v, i) for i, v in enumerate(nums))
        l, r = 0, len(arr) - 1
        while l < r:
            s = arr[l][0] + arr[r][0]
            if s == target:
                return sorted([arr[l][1], arr[r][1]])
            if s < target:
                l += 1
            else:
                r -= 1
        return []

    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """Approach 3: One-pass hash map complement lookup. Time O(n), Space O(n)."""
        seen = {}
        for i, x in enumerate(nums):
            comp = target - x
            if comp in seen:
                return [seen[comp], i]
            seen[x] = i
        return []


if __name__ == "__main__":
    sol = Solution()
    for a, t, exp in (([2, 7, 11, 15], 9, [0, 1]), ([3, 2, 4], 6, [1, 2]), ([3, 3], 6, [0, 1])):
        assert sol.twoSum_brute(a, t) == exp
        assert sol.twoSum_sort(a, t) == exp
        assert sol.twoSum(a, t) == exp
    print("1: all tests passed!")
