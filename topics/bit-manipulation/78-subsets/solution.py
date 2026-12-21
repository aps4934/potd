from __future__ import annotations
from typing import List


class Solution:
    def subsets_backtrack(self, nums: List[int]) -> List[List[int]]:
        """Approach 1: Recursive backtracking. Time O(n · 2^n), Space O(n)."""
        res: List[List[int]] = []
        path: List[int] = []

        def bt(i: int) -> None:
            if i == len(nums):
                res.append(path[:])
                return
            bt(i + 1)
            path.append(nums[i])
            bt(i + 1)
            path.pop()

        bt(0)
        return sorted(res)

    def subsets_iterative(self, nums: List[int]) -> List[List[int]]:
        """Approach 2: Iterative cascading doubling. Time O(n · 2^n), Space O(n · 2^n)."""
        res: List[List[int]] = [[]]
        for x in nums:
            res += [cur + [x] for cur in res]
        return sorted(res)

    def subsets(self, nums: List[int]) -> List[List[int]]:
        """Approach 3: Bitmask enumeration (0..2^n-1). Time O(n · 2^n), Space O(1) aux."""
        n = len(nums)
        res: List[List[int]] = []
        for mask in range(1 << n):
            res.append([nums[i] for i in range(n) if (mask >> i) & 1])
        return sorted(res)


if __name__ == "__main__":
    sol = Solution()
    exp = sorted([[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]])
    assert sol.subsets_backtrack([1,2,3]) == exp
    assert sol.subsets_iterative([1,2,3]) == exp
    assert sol.subsets([1,2,3]) == exp
    print("78: all tests passed!")
