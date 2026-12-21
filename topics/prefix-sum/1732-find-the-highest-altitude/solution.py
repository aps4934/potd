from __future__ import annotations
from itertools import accumulate
from typing import List


class Solution:
    def largestAltitude_array(self, gain: List[int]) -> int:
        """Approach 1: Full prefix sum array. Time O(n), Space O(n)."""
        alts = [0]
        for g in gain:
            alts.append(alts[-1] + g)
        return max(alts)

    def largestAltitude_accumulate(self, gain: List[int]) -> int:
        """Approach 2: itertools.accumulate generator. Time O(n), Space O(1)."""
        return max(accumulate(gain, initial=0))

    def largestAltitude(self, gain: List[int]) -> int:
        """Approach 3: Optimal O(1) space running sum. Time O(n), Space O(1)."""
        alt = best = 0
        for g in gain:
            alt += g
            if alt > best:
                best = alt
        return best


if __name__ == "__main__":
    sol = Solution()
    for g, exp in (([-5, 1, 5, 0, -7], 1), ([-4, -3, -2, -1, 4, 3, 2], 0), ([5], 5)):
        assert sol.largestAltitude_array(g) == exp
        assert sol.largestAltitude_accumulate(g) == exp
        assert sol.largestAltitude(g) == exp
    print("1732: all tests passed!")
