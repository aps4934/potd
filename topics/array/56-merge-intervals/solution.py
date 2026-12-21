from __future__ import annotations
from typing import List


class Solution:
    def merge_sort_sweep(self, intervals: List[List[int]]) -> List[List[int]]:
        """Approach 1: Sort by start + output merge list. Time O(n log n), Space O(n)."""
        res: List[List[int]] = []
        for s, e in sorted(intervals):
            if res and s <= res[-1][1]:
                res[-1][1] = max(res[-1][1], e)
            else:
                res.append([s, e])
        return res

    def merge_events(self, intervals: List[List[int]]) -> List[List[int]]:
        """Approach 2: Sweep-line events (+1 start, -1 end). Time O(n log n), Space O(n)."""
        events = []
        for s, e in intervals:
            events.append((s, -1))
            events.append((e, 1))
        events.sort()
        active = 0
        start = 0
        res: List[List[int]] = []
        for pos, delta in events:
            if delta == -1:
                if active == 0:
                    start = pos
                active += 1
            else:
                active -= 1
                if active == 0:
                    res.append([start, pos])
        return res

    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """Approach 3: In-place pointer merge after sort. Time O(n log n), Space O(1) extra."""
        arr = [list(x) for x in intervals]
        arr.sort(key=lambda x: x[0])
        k = 0
        for i in range(1, len(arr)):
            if arr[i][0] <= arr[k][1]:
                if arr[i][1] > arr[k][1]:
                    arr[k][1] = arr[i][1]
            else:
                k += 1
                arr[k] = arr[i]
        return arr[: k + 1] if arr else []


if __name__ == "__main__":
    sol = Solution()
    for iv, exp in (
        ([[1,3],[2,6],[8,10],[15,18]], [[1,6],[8,10],[15,18]]),
        ([[1,4],[4,5]], [[1,5]]),
        ([[4,7],[1,4]], [[1,7]]),
    ):
        assert sol.merge_sort_sweep(iv) == exp
        assert sol.merge_events(iv) == exp
        assert sol.merge(iv) == exp
    print("56: all tests passed!")
