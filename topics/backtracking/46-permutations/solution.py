from __future__ import annotations
from typing import List


class Solution:
    def permute_used(self, nums: List[int]) -> List[List[int]]:
        """Approach 1: Backtracking with used[] array. Time O(n · n!), Space O(n)."""
        n = len(nums)
        used = [False] * n
        path: List[int] = []
        res: List[List[int]] = []

        def bt() -> None:
            if len(path) == n:
                res.append(path[:])
                return
            for i in range(n):
                if used[i]:
                    continue
                used[i] = True
                path.append(nums[i])
                bt()
                path.pop()
                used[i] = False

        bt()
        return sorted(res)

    def permute_iterative(self, nums: List[int]) -> List[List[int]]:
        """Approach 2: Iterative insertion. Time O(n · n!), Space O(n · n!)."""
        perms: List[List[int]] = [[]]
        for x in nums:
            nxt = []
            for p in perms:
                for i in range(len(p) + 1):
                    nxt.append(p[:i] + [x] + p[i:])
            perms = nxt
        return sorted(perms)

    def permute(self, nums: List[int]) -> List[List[int]]:
        """Approach 3: Optimal in-place swap backtracking. Time O(n · n!), Space O(n) aux."""
        arr = list(nums)
        n = len(arr)
        res: List[List[int]] = []

        def bt(idx: int) -> None:
            if idx == n:
                res.append(arr[:])
                return
            for i in range(idx, n):
                arr[idx], arr[i] = arr[i], arr[idx]
                bt(idx + 1)
                arr[idx], arr[i] = arr[i], arr[idx]

        bt(0)
        return sorted(res)


if __name__ == "__main__":
    sol = Solution()
    exp = sorted([[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]])
    assert sol.permute_used([1,2,3]) == exp
    assert sol.permute_iterative([1,2,3]) == exp
    assert sol.permute([1,2,3]) == exp
    print("46: all tests passed!")
