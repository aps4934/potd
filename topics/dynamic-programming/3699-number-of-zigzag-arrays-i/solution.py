from __future__ import annotations

MOD = 10**9 + 7


class Solution:
    def zigZagArrays_brute(self, n: int, l: int, r: int) -> int:
        """Approach 1: Backtracking DFS (small inputs). Exponential."""
        vals = list(range(l, r + 1))

        def dfs(idx: int, prev: int, prev_dir: int) -> int:
            if idx == n:
                return 1
            total = 0
            for v in vals:
                if v == prev:
                    continue
                d = 1 if v > prev else -1
                if prev_dir != 0 and d == prev_dir:
                    continue
                total = (total + dfs(idx + 1, v, d)) % MOD
            return total

        return sum(dfs(1, v, 0) for v in vals) % MOD

    def zigZagArrays_2d(self, n: int, l: int, r: int) -> int:
        """Approach 2: Explicit up[]/down[] prefix-sum DP. Time O(n · m), Space O(m)."""
        m = r - l + 1
        if n == 1:
            return m % MOD
        up = [1] * m
        down = [1] * m
        for _ in range(n - 1):
            n_up = [0] * m
            n_dn = [0] * m
            pref = 0
            for v in range(m):
                n_up[v] = pref
                pref = (pref + down[v]) % MOD
            suf = 0
            for v in range(m - 1, -1, -1):
                n_dn[v] = suf
                suf = (suf + up[v]) % MOD
            up, down = n_up, n_dn
        return (sum(up) + sum(down)) % MOD

    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        """Approach 3: Optimal symmetry-reduced prefix-sum DP. Time O(n · m), Space O(m)."""
        m = r - l + 1
        if n == 1:
            return m % MOD
        up = [1] * m
        for _ in range(n - 1):
            suf = [0] * (m + 1)
            for j in range(m - 1, -1, -1):
                suf[j] = (suf[j + 1] + up[j]) % MOD
            up = [suf[m - v] for v in range(m)]
        return (2 * sum(up)) % MOD


if __name__ == "__main__":
    sol = Solution()
    for n, l, r, exp in ((3, 4, 5, 2), (3, 1, 3, 10), (2, 1, 3, 6), (4, 1, 3, 16)):
        assert sol.zigZagArrays_brute(n, l, r) == exp
        assert sol.zigZagArrays_2d(n, l, r) == exp
        assert sol.zigZagArrays(n, l, r) == exp
    print("3699: all tests passed!")
