from __future__ import annotations
from typing import List


class Solution:
    def trap_dp(self, height: List[int]) -> int:
        """Approach 1: Prefix/Suffix max arrays. Time O(n), Space O(n)."""
        n = len(height)
        if n == 0:
            return 0
        lm = [0] * n
        rm = [0] * n
        lm[0] = height[0]
        for i in range(1, n):
            lm[i] = max(lm[i - 1], height[i])
        rm[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            rm[i] = max(rm[i + 1], height[i])
        return sum(min(lm[i], rm[i]) - height[i] for i in range(n))

    def trap_stack(self, height: List[int]) -> int:
        """Approach 2: Monotonic decreasing stack. Time O(n), Space O(n)."""
        st: List[int] = []
        water = 0
        for i, h in enumerate(height):
            while st and h > height[st[-1]]:
                mid = st.pop()
                if not st:
                    break
                w = i - st[-1] - 1
                bounded = min(height[st[-1]], h) - height[mid]
                water += w * bounded
            st.append(i)
        return water

    def trap(self, height: List[int]) -> int:
        """Approach 3: Optimal two pointers. Time O(n), Space O(1)."""
        l, r = 0, len(height) - 1
        l_max = r_max = water = 0
        while l < r:
            if height[l] < height[r]:
                l_max = max(l_max, height[l])
                water += l_max - height[l]
                l += 1
            else:
                r_max = max(r_max, height[r])
                water += r_max - height[r]
                r -= 1
        return water


if __name__ == "__main__":
    sol = Solution()
    for h, exp in (([0,1,0,2,1,0,1,3,2,1,2,1], 6), ([4,2,0,3,2,5], 9), ([], 0)):
        assert sol.trap_dp(h) == exp
        assert sol.trap_stack(h) == exp
        assert sol.trap(h) == exp
    print("42: all tests passed!")
