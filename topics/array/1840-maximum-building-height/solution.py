from __future__ import annotations
from typing import List


class Solution:
    def maxBuilding_formula(self, n: int, restrictions: List[List[int]]) -> int:
        """Approach 1: Two-pass constraint propagation + max/diff formula. Time O(r log r), Space O(r)."""
        r = sorted([[1, 0]] + restrictions)
        if r[-1][0] != n:
            r.append([n, n - 1])
        m = len(r)
        for i in range(1, m):
            r[i][1] = min(r[i][1], r[i - 1][1] + r[i][0] - r[i - 1][0])
        for i in range(m - 2, -1, -1):
            r[i][1] = min(r[i][1], r[i + 1][1] + r[i + 1][0] - r[i][0])
        ans = 0
        for i in range(1, m):
            dx = r[i][0] - r[i - 1][0]
            h1, h2 = r[i - 1][1], r[i][1]
            ans = max(ans, max(h1, h2) + (dx - abs(h1 - h2)) // 2)
        return ans

    def maxBuilding_explicit(self, n: int, restrictions: List[List[int]]) -> int:
        """Approach 2: Separate id/height arrays + mid-point peak. Time O(r log r), Space O(r)."""
        pts = sorted([[1, 0]] + restrictions)
        if pts[-1][0] != n:
            pts.append([n, n - 1])
        ids = [p[0] for p in pts]
        hs = [p[1] for p in pts]
        m = len(pts)
        for i in range(1, m):
            hs[i] = min(hs[i], hs[i - 1] + ids[i] - ids[i - 1])
        for i in range(m - 2, -1, -1):
            hs[i] = min(hs[i], hs[i + 1] + ids[i + 1] - ids[i])
        best = 0
        for i in range(1, m):
            best = max(best, (hs[i - 1] + hs[i] + ids[i] - ids[i - 1]) // 2)
        return best

    def maxBuilding(self, n: int, restrictions: List[List[int]]) -> int:
        """Approach 3: Optimal in-place clean two-pass sweep. Time O(r log r), Space O(r)."""
        r = [[1, 0]] + [list(p) for p in restrictions]
        r.sort()
        if r[-1][0] != n:
            r.append([n, n - 1])
        for i in range(1, len(r)):
            r[i][1] = min(r[i][1], r[i - 1][1] + r[i][0] - r[i - 1][0])
        for i in range(len(r) - 2, -1, -1):
            r[i][1] = min(r[i][1], r[i + 1][1] + r[i + 1][0] - r[i][0])
        return max((r[i - 1][1] + r[i][1] + r[i][0] - r[i - 1][0]) // 2 for i in range(1, len(r)))


if __name__ == "__main__":
    sol = Solution()
    cases = [
        (5, [[2, 1], [4, 1]], 2),
        (6, [], 5),
        (10, [[5, 3], [2, 5], [7, 4], [10, 3]], 5),
    ]
    for n, res, exp in cases:
        assert sol.maxBuilding_formula(n, res) == exp
        assert sol.maxBuilding_explicit(n, res) == exp
        assert sol.maxBuilding(n, res) == exp
    print("1840: all tests passed!")
