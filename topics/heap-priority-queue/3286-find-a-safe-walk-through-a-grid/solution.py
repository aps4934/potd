from __future__ import annotations
import heapq
from collections import deque
from typing import List


class Solution:
    def findSafeWalk_dijkstra(self, grid: List[List[int]], health: int) -> bool:
        """Approach 1: Dijkstra shortest damage path. Time O(mn log(mn)), Space O(mn)."""
        m, n = len(grid), len(grid[0])
        dist = [[health] * n for _ in range(m)]
        dist[0][0] = grid[0][0]
        pq = [(grid[0][0], 0, 0)]
        while pq:
            d, r, c = heapq.heappop(pq)
            if d >= health:
                return False
            if r == m - 1 and c == n - 1:
                return True
            if d > dist[r][c]:
                continue
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    nd = d + grid[nr][nc]
                    if nd < dist[nr][nc]:
                        dist[nr][nc] = nd
                        heapq.heappush(pq, (nd, nr, nc))
        return False

    def findSafeWalk_bfs_states(self, grid: List[List[int]], health: int) -> bool:
        """Approach 2: Standard BFS tracking best remaining health. Time O(mn · H) worst, Space O(mn)."""
        m, n = len(grid), len(grid[0])
        best_h = [[-1] * n for _ in range(m)]
        start_h = health - grid[0][0]
        if start_h <= 0:
            return False
        best_h[0][0] = start_h
        q = deque([(0, 0, start_h)])
        while q:
            r, c, h = q.popleft()
            if r == m - 1 and c == n - 1:
                return True
            if h < best_h[r][c]:
                continue
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    nh = h - grid[nr][nc]
                    if nh > 0 and nh > best_h[nr][nc]:
                        best_h[nr][nc] = nh
                        q.append((nr, nc, nh))
        return False

    def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
        """Approach 3: Optimal 0-1 BFS using a deque. Time O(mn), Space O(mn)."""
        m, n = len(grid), len(grid[0])
        dist = [[health] * n for _ in range(m)]
        dist[0][0] = grid[0][0]
        if dist[0][0] >= health:
            return False
        dq = deque([(0, 0)])
        while dq:
            r, c = dq.popleft()
            if r == m - 1 and c == n - 1:
                return dist[r][c] < health
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    nd = dist[r][c] + grid[nr][nc]
                    if nd < dist[nr][nc]:
                        dist[nr][nc] = nd
                        if grid[nr][nc] == 0:
                            dq.appendleft((nr, nc))
                        else:
                            dq.append((nr, nc))
        return dist[m - 1][n - 1] < health


if __name__ == "__main__":
    sol = Solution()
    g1 = [[0, 1, 0, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 1, 0]]
    g2 = [[0, 1, 1, 0, 0, 0], [1, 0, 1, 0, 0, 0], [0, 1, 1, 1, 0, 1], [0, 0, 1, 0, 1, 0]]
    g3 = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    for g, h, exp in ((g1, 1, True), (g2, 3, False), (g3, 5, True), (g3, 4, False)):
        assert sol.findSafeWalk_dijkstra(g, h) == exp
        assert sol.findSafeWalk_bfs_states(g, h) == exp
        assert sol.findSafeWalk(g, h) == exp
    print("3286: all tests passed!")
