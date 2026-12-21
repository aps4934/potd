from __future__ import annotations
import heapq
from typing import List


class Solution:
    def maxIceCream_sort(self, costs: List[int], coins: int) -> int:
        """Approach 1: Greedy + Sort. Time O(n log n), Space O(n)."""
        bought = 0
        for c in sorted(costs):
            if c > coins:
                break
            coins -= c
            bought += 1
        return bought

    def maxIceCream_heap(self, costs: List[int], coins: int) -> int:
        """Approach 2: Min-heap greedy extraction. Time O(n + k log n), Space O(n)."""
        pq = list(costs)
        heapq.heapify(pq)
        bought = 0
        while pq and pq[0] <= coins:
            coins -= heapq.heappop(pq)
            bought += 1
        return bought

    def maxIceCream(self, costs: List[int], coins: int) -> int:
        """Approach 3: Optimal counting-sort greedy. Time O(n + M), Space O(M)."""
        mx = max(costs)
        cnt = [0] * (mx + 1)
        for c in costs:
            cnt[c] += 1
        bought = 0
        for price in range(1, mx + 1):
            if cnt[price] == 0:
                continue
            if coins < price:
                break
            take = min(cnt[price], coins // price)
            bought += take
            coins -= take * price
        return bought


if __name__ == "__main__":
    sol = Solution()
    cases = [
        ([1, 3, 2, 4, 1], 7, 4),
        ([10, 6, 8, 7, 7, 8], 5, 0),
        ([1, 6, 3, 1, 2, 5], 20, 6),
    ]
    for c, coins, exp in cases:
        assert sol.maxIceCream_sort(c, coins) == exp
        assert sol.maxIceCream_heap(c, coins) == exp
        assert sol.maxIceCream(c, coins) == exp
    print("1833: all tests passed!")
