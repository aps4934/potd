from __future__ import annotations
from typing import List

MOD = 10**9 + 7


class Solution:
    def zigZagArrays_dp2d(self, n: int, l: int, r: int) -> int:
        """Approach 1: Direct O(n · m^2) DP (for small n, m). Time O(n · m^2), Space O(m)."""
        m = r - l + 1
        if n == 1:
            return m % MOD
        up = [1] * m
        down = [1] * m
        for _ in range(n - 1):
            n_up = [0] * m
            n_dn = [0] * m
            for v in range(m):
                n_up[v] = sum(down[:v]) % MOD
                n_dn[v] = sum(up[v + 1 :]) % MOD
            up, down = n_up, n_dn
        return (sum(up) + sum(down)) % MOD

    def zigZagArrays_prefix(self, n: int, l: int, r: int) -> int:
        """Approach 2: Symmetry + prefix-sum O(n · m) DP. Time O(n · m), Space O(m)."""
        m = r - l + 1
        if n == 1:
            return m % MOD
        up = [1] * m
        for _ in range(n - 1):
            # n_up[v] = sum_{j >= m - v} up[j]
            suf = [0] * (m + 1)
            for j in range(m - 1, -1, -1):
                suf[j] = (suf[j + 1] + up[j]) % MOD
            up = [suf[m - v] for v in range(m)]
        return (2 * sum(up)) % MOD

    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        """Approach 3: Optimal Matrix Exponentiation using symmetry. Time O(m^3 log n), Space O(m^2)."""
        m = r - l + 1
        if n == 1:
            return m % MOD

        def mat_mul(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
            res = [[0] * m for _ in range(m)]
            for i in range(m):
                Ai = A[i]
                ri = res[i]
                for k in range(m):
                    aik = Ai[k]
                    if aik == 0:
                        continue
                    Bk = B[k]
                    for j in range(m):
                        ri[j] = (ri[j] + aik * Bk[j]) % MOD
            return res

        def mat_vec(A: List[List[int]], v: List[int]) -> List[int]:
            return [sum(A[i][j] * v[j] for j in range(m)) % MOD for i in range(m)]

        M = [[1 if v + j >= m else 0 for j in range(m)] for v in range(m)]
        vec = [1] * m
        exp = n - 1
        while exp > 0:
            if exp & 1:
                vec = mat_vec(M, vec)
            exp >>= 1
            if exp > 0:
                M = mat_mul(M, M)
        return (2 * sum(vec)) % MOD


if __name__ == "__main__":
    sol = Solution()
    for n, l, r, exp in ((3, 4, 5, 2), (3, 1, 3, 10), (2, 1, 3, 6), (4, 1, 3, 16)):
        assert sol.zigZagArrays_dp2d(n, l, r) == exp
        assert sol.zigZagArrays_prefix(n, l, r) == exp
        assert sol.zigZagArrays(n, l, r) == exp
    print("3700: all tests passed!")
