from __future__ import annotations
import heapq
from collections import deque
from typing import List


class Solution:
    def findMaxPathScore_dijkstra(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        """Approach 1: Binary search + Dijkstra on edges >= mid. Time O((V+E) log V log W), Space O(V+E)."""
        n = len(online)
        adj = [[] for _ in range(n)]
        costs = sorted({w for u, v, w in edges if online[u] and online[v]})
        for u, v, w in edges:
            if online[u] and online[v]:
                adj[u].append((v, w))

        def ok(thr: int) -> bool:
            dist = [k + 1] * n
            dist[0] = 0
            pq = [(0, 0)]
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                if u == n - 1:
                    return True
                for v, w in adj[u]:
                    if w >= thr and d + w < dist[v]:
                        dist[v] = d + w
                        heapq.heappush(pq, (dist[v], v))
            return dist[n - 1] <= k

        lo, hi, ans = 0, len(costs) - 1, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if ok(costs[mid]):
                ans = costs[mid]
                lo = mid + 1
            else:
                hi = mid - 1
        return ans

    def findMaxPathScore_topo(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        """Approach 2: Binary search + DAG DP in topological order. Time O((V+E) log W), Space O(V+E)."""
        n = len(online)
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        costs = sorted({w for u, v, w in edges if online[u] and online[v]})
        for u, v, w in edges:
            if online[u] and online[v]:
                adj[u].append((v, w))
                indeg[v] += 1
        q = deque(i for i in range(n) if indeg[i] == 0)
        topo = []
        while q:
            u = q.popleft()
            topo.append(u)
            for v, _ in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)

        def ok(thr: int) -> bool:
            dist = [k + 1] * n
            dist[0] = 0
            for u in topo:
                if dist[u] > k:
                    continue
                for v, w in adj[u]:
                    if w >= thr and dist[u] + w < dist[v]:
                        dist[v] = dist[u] + w
            return dist[n - 1] <= k

        lo, hi, ans = 0, len(costs) - 1, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if ok(costs[mid]):
                ans = costs[mid]
                lo = mid + 1
            else:
                hi = mid - 1
        return ans

    def findMaxPathScore(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        """Approach 3: Descending edge-threshold Binary Search + Top-Down Memoized DAG DFS. Time O((V+E) log W), Space O(V+E)."""
        from functools import lru_cache
        n = len(online)
        adj = [[] for _ in range(n)]
        costs = sorted({w for u, v, w in edges if online[u] and online[v]})
        for u, v, w in edges:
            if online[u] and online[v]:
                adj[u].append((v, w))

        def ok(thr: int) -> bool:
            @lru_cache(None)
            def dfs(u: int) -> int:
                if u == n - 1:
                    return 0
                best = k + 1
                for v, w in adj[u]:
                    if w >= thr:
                        sub = w + dfs(v)
                        if sub < best:
                            best = sub
                return best

            return dfs(0) <= k

        lo, hi, ans = 0, len(costs) - 1, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if ok(costs[mid]):
                ans = costs[mid]
                lo = mid + 1
            else:
                hi = mid - 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    c1 = ([[0, 1, 5], [1, 3, 10], [0, 2, 3], [2, 3, 4]], [True, True, True, True], 10, 3)
    c2 = ([[0, 1, 7], [1, 4, 5], [0, 2, 6], [2, 3, 6], [3, 4, 2], [2, 4, 6]], [True, True, True, False, True], 12, 6)
    c3 = ([[0, 1, 10]], [True, True], 5, -1)
    for e, on, k, exp in (c1, c2, c3):
        assert sol.findMaxPathScore_dijkstra(e, on, k) == exp
        assert sol.findMaxPathScore_topo(e, on, k) == exp
        assert sol.findMaxPathScore(e, on, k) == exp
    print("3620: all tests passed!")
