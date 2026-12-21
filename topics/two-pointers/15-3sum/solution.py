from __future__ import annotations
from typing import List


class Solution:
    def threeSum_brute(self, nums: List[int]) -> List[List[int]]:
        """Approach 1: Brute force with set deduplication. Time O(n^3), Space O(n)."""
        n = len(nums)
        s = sorted(nums)
        res = set()
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    if s[i] + s[j] + s[k] == 0:
                        res.add((s[i], s[j], s[k]))
        return [list(t) for t in sorted(res)]

    def threeSum_hash(self, nums: List[int]) -> List[List[int]]:
        """Approach 2: Sort + inner hash set. Time O(n^2), Space O(n)."""
        s = sorted(nums)
        res = set()
        n = len(s)
        for i in range(n):
            if i > 0 and s[i] == s[i - 1]:
                continue
            seen = set()
            for j in range(i + 1, n):
                comp = -s[i] - s[j]
                if comp in seen:
                    res.add((s[i], comp, s[j]))
                seen.add(s[j])
        return [list(t) for t in sorted(res)]

    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """Approach 3: Optimal sort + two pointers. Time O(n^2), Space O(1) extra."""
        s = sorted(nums)
        n = len(s)
        res: List[List[int]] = []
        for i in range(n - 2):
            if i > 0 and s[i] == s[i - 1]:
                continue
            if s[i] > 0:
                break
            l, r = i + 1, n - 1
            while l < r:
                tot = s[i] + s[l] + s[r]
                if tot == 0:
                    res.append([s[i], s[l], s[r]])
                    l += 1
                    r -= 1
                    while l < r and s[l] == s[l - 1]:
                        l += 1
                    while l < r and s[r] == s[r + 1]:
                        r -= 1
                elif tot < 0:
                    l += 1
                else:
                    r -= 1
        return res


if __name__ == "__main__":
    sol = Solution()
    for a, exp in (([-1,0,1,2,-1,-4], [[-1,-1,2],[-1,0,1]]), ([0,1,1], []), ([0,0,0], [[0,0,0]])):
        assert sol.threeSum_brute(a) == exp
        assert sol.threeSum_hash(a) == exp
        assert sol.threeSum(a) == exp
    print("15: all tests passed!")
