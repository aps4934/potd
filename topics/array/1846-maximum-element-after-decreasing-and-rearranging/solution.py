from __future__ import annotations
from typing import List


class Solution:
    def maximumElementAfterDecrementingAndRearranging_sort(self, arr: List[int]) -> int:
        """Approach 1: Sort + clamp adjacent gap. Time O(n log n), Space O(n)."""
        a = sorted(arr)
        a[0] = 1
        for i in range(1, len(a)):
            if a[i] > a[i - 1] + 1:
                a[i] = a[i - 1] + 1
        return a[-1]

    def maximumElementAfterDecrementingAndRearranging_greedy(self, arr: List[int]) -> int:
        """Approach 2: Sort + single running answer. Time O(n log n), Space O(1) extra."""
        ans = 0
        for x in sorted(arr):
            if x > ans:
                ans += 1
        return ans

    def maximumElementAfterDecrementingAndRearranging(self, arr: List[int]) -> int:
        """Approach 3: Optimal O(n) counting bucket sweep. Time O(n), Space O(n)."""
        n = len(arr)
        cnt = [0] * (n + 1)
        for x in arr:
            cnt[min(x, n)] += 1
        ans = 0
        for v in range(1, n + 1):
            ans = min(ans + cnt[v], v)
        return ans


if __name__ == "__main__":
    sol = Solution()
    cases = [
        ([2, 2, 1, 2, 1], 2),
        ([100, 1, 1000], 3),
        ([1, 2, 3, 4, 5], 5),
        ([73, 98, 9], 3),
    ]
    for a, exp in cases:
        assert sol.maximumElementAfterDecrementingAndRearranging_sort(a) == exp
        assert sol.maximumElementAfterDecrementingAndRearranging_greedy(a) == exp
        assert sol.maximumElementAfterDecrementingAndRearranging(a) == exp
    print("1846: all tests passed!")
