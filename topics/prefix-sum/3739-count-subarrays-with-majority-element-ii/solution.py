from __future__ import annotations
from typing import List


class Solution:
    def countMajoritySubarrays_brute(self, nums: List[int], target: int) -> int:
        """Approach 1: Brute force subarray count. Time O(n^2), Space O(1)."""
        n = len(nums)
        ans = 0
        for i in range(n):
            bal = 0
            for j in range(i, n):
                bal += 1 if nums[j] == target else -1
                if bal > 0:
                    ans += 1
        return ans

    def countMajoritySubarrays_bit(self, nums: List[int], target: int) -> int:
        """Approach 2: Prefix sum + Fenwick Tree (BIT). Time O(n log n), Space O(n)."""
        n = len(nums)
        offset = n + 2
        size = 2 * n + 5
        bit = [0] * (size + 1)

        def add(idx: int) -> None:
            while idx <= size:
                bit[idx] += 1
                idx += idx & -idx

        def query(idx: int) -> int:
            s = 0
            while idx > 0:
                s += bit[idx]
                idx -= idx & -idx
            return s

        pref = 0
        add(pref + offset)
        ans = 0
        for x in nums:
            pref += 1 if x == target else -1
            ans += query(pref + offset - 1)
            add(pref + offset)
        return ans

    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        """Approach 3: Optimal O(n) running `less` counter using ±1 prefix step. Time O(n), Space O(n)."""
        n = len(nums)
        freq = [0] * (2 * n + 3)
        off = n + 1
        pref = less = ans = 0
        freq[off] = 1
        for x in nums:
            if x == target:
                less += freq[pref + off]
                pref += 1
            else:
                pref -= 1
                less -= freq[pref + off]
            ans += less
            freq[pref + off] += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    cases = [
        ([1, 2, 2, 3], 2, 5),
        ([1, 1, 1, 1], 1, 10),
        ([1, 2, 3], 4, 0),
        ([2, 1, 2, 1, 2], 2, 6),
    ]
    for nums, t, exp in cases:
        assert sol.countMajoritySubarrays_brute(nums, t) == exp
        assert sol.countMajoritySubarrays_bit(nums, t) == exp
        assert sol.countMajoritySubarrays(nums, t) == exp
    print("3739: all tests passed!")
