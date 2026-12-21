from __future__ import annotations
from functools import lru_cache
from typing import List, Tuple

MOD = 10**9 + 7


class Solution:
    def pathsWithMaxScore_memo(self, board: List[str]) -> List[int]:
        """Approach 1: Top-down memoized DP. Time O(n^2), Space O(n^2)."""
        n = len(board)

        @lru_cache(None)
        def dp(r: int, c: int) -> Tuple[int, int]:
            if r < 0 or c < 0 or board[r][c] == "X":
                return (-1, 0)
            if r == 0 and c == 0:
                return (0, 1)
            val = 0 if board[r][c] == "S" else int(board[r][c])
            best, cnt = -1, 0
            for nr, nc in ((r - 1, c), (r, c - 1), (r - 1, c - 1)):
                s, w = dp(nr, nc)
                if s > best:
                    best, cnt = s, w
                elif s == best and s >= 0:
                    cnt = (cnt + w) % MOD
            return (-1, 0) if best < 0 else (best + val, cnt)

        s, w = dp(n - 1, n - 1)
        return [0, 0] if s < 0 else [s, w]

    def pathsWithMaxScore_2d(self, board: List[str]) -> List[int]:
        """Approach 2: Bottom-up 2D DP. Time O(n^2), Space O(n^2)."""
        n = len(board)
        score = [[-1] * (n + 1) for _ in range(n + 1)]
        ways = [[0] * (n + 1) for _ in range(n + 1)]
        score[n - 1][n - 1] = 0
        ways[n - 1][n - 1] = 1
        for r in range(n - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                if (r == n - 1 and c == n - 1) or board[r][c] == "X":
                    continue
                best, cnt = -1, 0
                for nr, nc in ((r + 1, c), (r, c + 1), (r + 1, c + 1)):
                    if score[nr][nc] > best:
                        best, cnt = score[nr][nc], ways[nr][nc]
                    elif score[nr][nc] == best and best >= 0:
                        cnt = (cnt + ways[nr][nc]) % MOD
                if best >= 0:
                    add = 0 if board[r][c] == "E" else int(board[r][c])
                    score[r][c] = best + add
                    ways[r][c] = cnt
        return [0, 0] if score[0][0] < 0 else [score[0][0], ways[0][0]]

    def pathsWithMaxScore(self, board: List[str]) -> List[int]:
        """Approach 3: Space-optimized 1D rolling row DP. Time O(n^2), Space O(n)."""
        n = len(board)
        nxt_s = [-1] * (n + 1)
        nxt_w = [0] * (n + 1)
        for r in range(n - 1, -1, -1):
            cur_s = [-1] * (n + 1)
            cur_w = [0] * (n + 1)
            for c in range(n - 1, -1, -1):
                if r == n - 1 and c == n - 1:
                    cur_s[c], cur_w[c] = 0, 1
                    continue
                if board[r][c] == "X":
                    continue
                best, cnt = -1, 0
                for s, w in ((nxt_s[c], nxt_w[c]), (cur_s[c + 1], cur_w[c + 1]), (nxt_s[c + 1], nxt_w[c + 1])):
                    if s > best:
                        best, cnt = s, w
                    elif s == best and best >= 0:
                        cnt = (cnt + w) % MOD
                if best >= 0:
                    add = 0 if board[r][c] == "E" else int(board[r][c])
                    cur_s[c], cur_w[c] = best + add, cnt
            nxt_s, nxt_w = cur_s, cur_w
        return [0, 0] if nxt_s[0] < 0 else [nxt_s[0], nxt_w[0]]


if __name__ == "__main__":
    sol = Solution()
    cases = [
        (["E23", "2X2", "12S"], [7, 1]),
        (["E12", "1X1", "21S"], [4, 2]),
        (["E11", "XXX", "11S"], [0, 0]),
    ]
    for b, exp in cases:
        assert sol.pathsWithMaxScore_memo(b) == exp
        assert sol.pathsWithMaxScore_2d(b) == exp
        assert sol.pathsWithMaxScore(b) == exp
    print("1301: all tests passed!")
