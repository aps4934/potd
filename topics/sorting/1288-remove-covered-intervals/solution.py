from __future__ import annotations
from typing import List


class Solution:
    def removeCoveredIntervals_brute(self, intervals: List[List[int]]) -> int:
        """Approach 1: Pairwise comparison. Time O(n^2), Space O(1)."""
        n = len(intervals)
        removed = 0
        for i, (a, b) in enumerate(intervals):
            for j, (c, d) in enumerate(intervals):
                if i != j and c <= a and b <= d:
                    removed += 1
                    break
        return n - removed

    def removeCoveredIntervals_track_prev(self, intervals: List[List[int]]) -> int:
        """Approach 2: Sort by start ASC, handle ties explicitly. Time O(n log n), Space O(n)."""
        intervals = sorted(intervals, key=lambda x: x[0])
        kept = []
        for s, e in intervals:
            if kept and kept[-1][0] <= s and e <= kept[-1][1]:
                continue
            if kept and kept[-1][0] == s and kept[-1][1] < e:
                kept[-1] = [s, e]
            else:
                kept.append([s, e])
        return len(kept)

    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        """Approach 3: Optimal sort (start ASC, end DESC) + maxEnd sweep. Time O(n log n), Space O(1) extra."""
        ordered = sorted(intervals, key=lambda x: (x[0], -x[1]))
        kept = 0
        max_end = -1
        for _, e in ordered:
            if e > max_end:
                kept += 1
                max_end = e
        return kept


if __name__ == "__main__":
    sol = Solution()
    cases = [
        ([[1, 4], [3, 6], [2, 8]], 2),
        ([[1, 4], [2, 3]], 1),
        ([[1, 2], [1, 4], [3, 4]], 1),
        ([[3, 10], [4, 10], [5, 11]], 2),
    ]
    for iv, exp in cases:
        assert sol.removeCoveredIntervals_brute(iv) == exp
        assert sol.removeCoveredIntervals_track_prev(iv) == exp
        assert sol.removeCoveredIntervals(iv) == exp
    print("1288: all tests passed!")
