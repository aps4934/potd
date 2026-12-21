from __future__ import annotations
from typing import List


class Solution:
    def countMajoritySubarrays_brute(self, nums: List[int], target: int) -> int:
        """Approach 1: Brute force. Time O(n^2), Space O(1)."""
        n = len(nums)
        ans = 0
        for i in range(n):
            t_cnt = 0
            for j in range(i, n):
                if nums[j] == target:
                    t_cnt += 1
                if t_cnt * 2 > j - i + 1:
                    ans += 1
        return ans

    def countMajoritySubarrays_merge(self, nums: List[int], target: int) -> int:
        """Approach 2: Prefix sums + Merge-Sort pair counting. Time O(n log n), Space O(n)."""
        pref = [0]
        for x in nums:
            pref.append(pref[-1] + (1 if x == target else -1))

        def sort_count(l: int, r: int) -> int:
            if r - l <= 1:
                return 0
            m = (l + r) // 2
            cnt = sort_count(l, m) + sort_count(m, r)
            i = l
            for j in range(m, r):
                while i < m and pref[i] < pref[j]:
                    i += 1
                cnt += i - l
            pref[l:r] = sorted(pref[l:r])
            return cnt

        return sort_count(0, len(pref))

    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        """Approach 3: Optimal O(n) running `less` counter. Time O(n), Space O(n)."""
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
        ([5, 1, 5, 5], 5, 7),
    ]
    for nums, t, exp in cases:
        assert sol.countMajoritySubarrays_brute(nums, t) == exp
        assert sol.countMajoritySubarrays_merge(nums, t) == exp
        assert sol.countMajoritySubarrays(nums, t) == exp
    print("3737: all tests passed!")
