from __future__ import annotations
from typing import List


class Solution:
    def productExceptSelf_arrays(self, nums: List[int]) -> List[int]:
        """Approach 1: Separate prefix & suffix arrays. Time O(n), Space O(n)."""
        n = len(nums)
        pref = [1] * n
        suf = [1] * n
        for i in range(1, n):
            pref[i] = pref[i - 1] * nums[i - 1]
        for i in range(n - 2, -1, -1):
            suf[i] = suf[i + 1] * nums[i + 1]
        return [pref[i] * suf[i] for i in range(n)]

    def productExceptSelf_zeros(self, nums: List[int]) -> List[int]:
        """Approach 2: Zero-count & total product (reference). Time O(n), Space O(1) extra."""
        zeros = nums.count(0)
        if zeros >= 2:
            return [0] * len(nums)
        prod = 1
        for x in nums:
            if x != 0:
                prod *= x
        if zeros == 1:
            return [prod if x == 0 else 0 for x in nums]
        return [prod // x for x in nums]

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """Approach 3: Optimal O(1) extra space two-pass. Time O(n), Space O(1) extra."""
        n = len(nums)
        ans = [1] * n
        pref = 1
        for i in range(n):
            ans[i] = pref
            pref *= nums[i]
        suf = 1
        for i in range(n - 1, -1, -1):
            ans[i] *= suf
            suf *= nums[i]
        return ans


if __name__ == "__main__":
    sol = Solution()
    for a, exp in (([1,2,3,4], [24,12,8,6]), ([-1,1,0,-3,3], [0,0,9,0,0])):
        assert sol.productExceptSelf_arrays(a) == exp
        assert sol.productExceptSelf_zeros(a) == exp
        assert sol.productExceptSelf(a) == exp
    print("238: all tests passed!")
