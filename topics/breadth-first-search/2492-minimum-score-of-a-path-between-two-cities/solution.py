from __future__ import annotations
from collections import deque
from typing import List


class Solution:
    def minScore_dfs(self, n: int, roads: List[List[int]]) -> int:
        """Approach 1: Iterative DFS on component of node 1. Time O(V+E), Space O(V+E)."""
        adj: List[List[tuple]] = [[] for _ in range(n + 1)]
        for u, v, w in roads:
            adj[u].append((v, w))
            adj[v].append((u, w))
        vis = [False] * (n + 1)
        vis[1] = True
        st = [1]
        ans = float("inf")
        while st:
            u = st.pop()
            for v, w in adj[u]:
                if w < ans:
                    ans = w
                if not vis[v]:
                    vis[v] = True
                    st.append(v)
        return int(ans)

    def minScore_bfs(self, n: int, roads: List[List[int]]) -> int:
        """Approach 2: BFS on component of node 1. Time O(V+E), Space O(V+E)."""
        adj: List[List[tuple]] = [[] for _ in range(n + 1)]
        for u, v, w in roads:
            adj[u].append((v, w))
            adj[v].append((u, w))
        vis = [False] * (n + 1)
        vis[1] = True
        q = deque([1])
        ans = float("inf")
        while q:
            u = q.popleft()
            for v, w in adj[u]:
                if w < ans:
                    ans = w
                if not vis[v]:
                    vis[v] = True
                    q.append(v)
        return int(ans)

    def minScore(self, n: int, roads: List[List[int]]) -> int:
        """Approach 3: Union-Find (DSU) component check. Time O((V+E) α(V)), Space O(V)."""
        parent = list(range(n + 1))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v, _ in roads:
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[rv] = ru

        root1 = find(1)
        return min(w for u, _, w in roads if find(u) == root1)


if __name__ == "__main__":
    sol = Solution()
    cases = [
        (4, [[1, 2, 9], [2, 3, 6], [2, 4, 5], [1, 4, 7]], 5),
        (4, [[1, 2, 2], [1, 3, 4], [3, 4, 7]], 2),
        (6, [[1, 2, 10], [2, 3, 20], [4, 5, 1]], 10),
    ]
    for n, r, exp in cases:
        assert sol.minScore_dfs(n, r) == exp
        assert sol.minScore_bfs(n, r) == exp
        assert sol.minScore(n, r) == exp
    print("2492: all tests passed!")
