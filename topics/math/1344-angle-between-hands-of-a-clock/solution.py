from __future__ import annotations


class Solution:
    def angleClock_relative(self, hour: int, minutes: int) -> float:
        """Approach 1: Relative angular speed (5.5 deg/min). Time O(1), Space O(1)."""
        diff = abs(30.0 * (hour % 12) - 5.5 * minutes)
        return min(diff, 360.0 - diff)

    def angleClock_integer_half(self, hour: int, minutes: int) -> float:
        """Approach 2: Exact integer math in half-degrees (no rounding error). Time O(1), Space O(1)."""
        h_half = (hour % 12) * 60 + minutes
        m_half = minutes * 12
        diff = abs(h_half - m_half)
        return min(diff, 720 - diff) / 2.0

    def angleClock(self, hour: int, minutes: int) -> float:
        """Approach 3: Direct hour & minute hand angles. Time O(1), Space O(1)."""
        h_angle = (hour % 12) * 30.0 + minutes * 0.5
        m_angle = minutes * 6.0
        diff = abs(h_angle - m_angle)
        return min(diff, 360.0 - diff)


if __name__ == "__main__":
    sol = Solution()
    for h, m, exp in ((12, 30, 165.0), (3, 30, 75.0), (3, 15, 7.5), (12, 0, 0.0)):
        assert abs(sol.angleClock_relative(h, m) - exp) < 1e-9
        assert abs(sol.angleClock_integer_half(h, m) - exp) < 1e-9
        assert abs(sol.angleClock(h, m) - exp) < 1e-9
    print("1344: all tests passed!")
