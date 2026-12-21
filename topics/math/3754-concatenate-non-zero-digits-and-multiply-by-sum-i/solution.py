from __future__ import annotations


class Solution:
    def sumAndMultiply_string(self, n: int) -> int:
        """Approach 1: String filtering. Time O(d), Space O(d)."""
        digits = [c for c in str(n) if c != "0"]
        if not digits:
            return 0
        x = int("".join(digits))
        return x * sum(int(c) for c in digits)

    def sumAndMultiply_stack(self, n: int) -> int:
        """Approach 2: Digit stack (extract LSB->MSB, rebuild MSB->LSB). Time O(d), Space O(d)."""
        st = []
        while n > 0:
            d = n % 10
            if d:
                st.append(d)
            n //= 10
        x = s = 0
        while st:
            d = st.pop()
            x = x * 10 + d
            s += d
        return x * s

    def sumAndMultiply(self, n: int) -> int:
        """Approach 3: Optimal O(1) space place-value accumulation. Time O(d), Space O(1)."""
        x = s = 0
        place = 1
        while n > 0:
            d = n % 10
            if d:
                x += d * place
                place *= 10
                s += d
            n //= 10
        return x * s


if __name__ == "__main__":
    sol = Solution()
    cases = [(10203004, 12340), (1000, 1), (0, 0), (505, 550), (9, 81)]
    for n, exp in cases:
        assert sol.sumAndMultiply_string(n) == exp
        assert sol.sumAndMultiply_stack(n) == exp
        assert sol.sumAndMultiply(n) == exp
    print("3754: all tests passed!")
