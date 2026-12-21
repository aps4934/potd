from __future__ import annotations
from typing import List


class Solution:
    def generateParenthesis_dp(self, n: int) -> List[str]:
        """Approach 1: Catalan DP decomposition '(' + A + ')' + B. Time O(C_n · n), Space O(C_n · n)."""
        dp: List[List[str]] = [[""]]
        for k in range(1, n + 1):
            cur = []
            for i in range(k):
                for a in dp[i]:
                    for b in dp[k - 1 - i]:
                        cur.append(f"({a}){b}")
            dp.append(cur)
        return sorted(dp[n])

    def generateParenthesis_bfs(self, n: int) -> List[str]:
        """Approach 2: Iterative BFS level expansion. Time O(C_n · n), Space O(C_n · n)."""
        level = [("", 0, 0)]
        for _ in range(2 * n):
            nxt = []
            for s, o, c in level:
                if o < n:
                    nxt.append((s + "(", o + 1, c))
                if c < o:
                    nxt.append((s + ")", o, c + 1))
            level = nxt
        return sorted(s for s, _, _ in level)

    def generateParenthesis(self, n: int) -> List[str]:
        """Approach 3: Classic backtracking DFS. Time O(C_n · n), Space O(n) aux."""
        res: List[str] = []
        path: List[str] = []

        def bt(o: int, c: int) -> None:
            if o == n and c == n:
                res.append("".join(path))
                return
            if o < n:
                path.append("(")
                bt(o + 1, c)
                path.pop()
            if c < o:
                path.append(")")
                bt(o, c + 1)
                path.pop()

        bt(0, 0)
        return sorted(res)


if __name__ == "__main__":
    sol = Solution()
    exp3 = sorted(["((()))","(()())","(())()","()(())","()()()"])
    assert sol.generateParenthesis_dp(3) == exp3
    assert sol.generateParenthesis_bfs(3) == exp3
    assert sol.generateParenthesis(3) == exp3
    assert sol.generateParenthesis(1) == ["()"]
    print("22: all tests passed!")
