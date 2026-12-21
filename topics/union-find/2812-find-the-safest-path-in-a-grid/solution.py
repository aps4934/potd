from __future__ import annotations
import heapq
from collections import deque
from typing import List


class Solution:
    def _dist_map(self, grid: List[List[int]]) -> List[List[int]]:
        n = len(grid)
        dist = [[-1] * n for _ in range(n)]
        q = deque()
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    dist[r][c] = 0
                    q.append((r, c))
        while q:
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))
        return dist

    def maximumSafenessFactor_bsearch(self, grid: List[List[int]]) -> int:
        """Approach 1: Multi-source BFS + Binary Search + BFS. Time O(n^2 log n), Space O(n^2)."""
        n = len(grid)
        dist = self._dist_map(grid)

        def ok(thr: int) -> bool:
            if dist[0][0] < thr or dist[n - 1][n - 1] < thr:
                return False
            vis = [[False] * n for _ in range(n)]
            vis[0][0] = True
            q = deque([(0, 0)])
            while q:
                r, c = q.popleft()
                if r == n - 1 and c == n - 1:
                    return True
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and not vis[nr][nc] and dist[nr][nc] >= thr:
                        vis[nr][nc] = True
                        q.append((nr, nc))
            return False

        lo, hi, ans = 0, min(dist[0][0], dist[n - 1][n - 1]), 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if ok(mid):
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans

    def maximumSafenessFactor_dsu(self, grid: List[List[int]]) -> int:
        """Approach 2: Multi-source BFS + Union-Find descending safeness. Time O(n^2 α(n^2)), Space O(n^2)."""
        n = len(grid)
        dist = self._dist_map(grid)
        max_d = max(max(row) for row in dist)
        buckets = [[] for _ in range(max_d + 1)]
        for r in range(n):
            for c in range(n):
                buckets[dist[r][c]].append((r, c))

        parent = list(range(n * n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def unite(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        active = [[False] * n for _ in range(n)]
        for d in range(max_d, -1, -1):
            for r, c in buckets[d]:
                active[r][c] = True
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and active[nr][nc]:
                        unite(r * n + c, nr * n + nc)
            if find(0) == find(n * n - 1):
                return d
        return 0

    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        """Approach 3: Multi-source BFS + Max-Heap Dijkstra. Time O(n^2 log n), Space O(n^2)."""
        n = len(grid)
        dist = self._dist_map(grid)
        pq = [(-dist[0][0], 0, 0)]
        vis = [[False] * n for _ in range(n)]
        vis[0][0] = True
        while pq:
            neg_d, r, c = heapq.heappop(pq)
            d = -neg_d
            if r == n - 1 and c == n - 1:
                return d
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and not vis[nr][nc]:
                    vis[nr][nc] = True
                    heapq.heappush(pq, (-min(d, dist[nr][nc]), nr, nc))
        return 0


if __name__ == "__main__":
    sol = Solution()
    cases = [
        ([[1, 0, 0], [0, 0, 0], [0, 0, 1]], 0),
        ([[0, 0, 1], [0, 0, 0], [0, 0, 0]], 2),
        ([[0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]], 2),
    ]
    for g, exp in cases:
        assert sol.maximumSafenessFactor_bsearch(g) == exp
        assert sol.maximumSafenessFactor_dsu(g) == exp
        assert sol.maximumSafenessFactor(g) == exp
    print("2812: all tests passed!")
