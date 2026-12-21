from __future__ import annotations
from typing import List


class Solution:
    def combinationSum_take_skip(self, candidates: List[int], target: int) -> List[List[int]]:
        """Approach 1: Binary take/skip recursion. Exponential, Space O(target)."""
        cands = sorted(candidates)
        res: List[List[int]] = []
        path: List[int] = []

        def dfs(i: int, rem: int) -> None:
            if rem == 0:
                res.append(path[:])
                return
            if i == len(cands) or rem < 0:
                return
            path.append(cands[i])
            dfs(i, rem - cands[i])
            path.pop()
            dfs(i + 1, rem)

        dfs(0, target)
        return sorted(res)

    def combinationSum_dp(self, candidates: List[int], target: int) -> List[List[int]]:
        """Approach 2: Unbounded knapsack DP building combinations. Time O(n · T · #sol)."""
        dp: List[List[List[int]]] = [[] for _ in range(target + 1)]
        dp[0] = [[]]
        for c in sorted(candidates):
            for s in range(c, target + 1):
                for comb in dp[s - c]:
                    dp[s].append(comb + [c])
        return sorted(dp[target])

    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        """Approach 3: Sorted backtracking with early break pruning."""
        cands = sorted(candidates)
        res: List[List[int]] = []
        path: List[int] = []

        def bt(start: int, rem: int) -> None:
            if rem == 0:
                res.append(path[:])
                return
            for i in range(start, len(cands)):
                if cands[i] > rem:
                    break
                path.append(cands[i])
                bt(i, rem - cands[i])
                path.pop()

        bt(0, target)
        return sorted(res)


if __name__ == "__main__":
    sol = Solution()
    for c, t, exp in (([2,3,6,7], 7, [[2,2,3],[7]]), ([2,3,5], 8, [[2,2,2,2],[2,3,3],[3,5]]), ([2], 1, [])):
        assert sol.combinationSum_take_skip(c, t) == exp
        assert sol.combinationSum_dp(c, t) == exp
        assert sol.combinationSum(c, t) == exp
    print("39: all tests passed!")
