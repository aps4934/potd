from __future__ import annotations
from collections import Counter
from typing import Dict, List


class Solution:
    def maximumLength_brute(self, nums: List[int]) -> int:
        """Approach 1: Check every distinct base without skipping. Time O(n log log M), Space O(n)."""
        freq = Counter(nums)
        ans = 1
        if 1 in freq:
            ans = freq[1] if freq[1] % 2 == 1 else freq[1] - 1
        for x in freq:
            if x == 1:
                continue
            v = x
            length = 0
            while v in freq and freq[v] >= 2:
                length += 2
                v *= v
            length = length + 1 if v in freq else length - 1
            if length > ans:
                ans = length
        return ans

    def maximumLength_memo(self, nums: List[int]) -> int:
        """Approach 2: Memoized chain depth from peaks downward. Time O(n), Space O(n)."""
        freq = Counter(nums)
        memo: Dict[int, int] = {}

        def best_from(x: int) -> int:
            if x in memo:
                return memo[x]
            if freq[x] == 1:
                memo[x] = 1
                return 1
            sq = x * x
            if sq in freq:
                memo[x] = 2 + best_from(sq)
            else:
                memo[x] = 1
            return memo[x]

        ans = freq[1] if freq[1] % 2 == 1 else max(1, freq[1] - 1)
        for x in freq:
            if x != 1:
                ans = max(ans, best_from(x))
        return ans

    def maximumLength(self, nums: List[int]) -> int:
        """Approach 3: Optimal sorted-chain greedy skipping visited squares. Time O(n log n), Space O(n)."""
        freq = Counter(nums)
        ans = freq[1] if freq[1] % 2 == 1 else max(1, freq[1] - 1)
        seen = {1}
        for x in sorted(freq):
            if x in seen:
                continue
            v = x
            length = 0
            while freq.get(v, 0) >= 2:
                seen.add(v)
                length += 2
                v *= v
            if freq.get(v, 0) == 1:
                seen.add(v)
                length += 1
            else:
                length -= 1
            if length > ans:
                ans = length
        return ans


if __name__ == "__main__":
    sol = Solution()
    cases = [
        ([5, 4, 1, 2, 2], 3),
        ([1, 3, 2, 4], 1),
        ([1, 1, 1, 1], 3),
        ([2, 2, 4, 4, 16], 5),
        ([1, 1, 1], 3),
    ]
    for a, exp in cases:
        assert sol.maximumLength_brute(a) == exp
        assert sol.maximumLength_memo(a) == exp
        assert sol.maximumLength(a) == exp
    print("3020: all tests passed!")
