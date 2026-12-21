from __future__ import annotations


class Solution:
    def isPalindrome_clean(self, s: str) -> bool:
        """Approach 1: Filter + reverse compare. Time O(n), Space O(n)."""
        clean = [c.lower() for c in s if c.isalnum()]
        return clean == clean[::-1]

    def isPalindrome_rec(self, s: str) -> bool:
        """Approach 2: Filtered recursive check. Time O(n), Space O(n)."""
        clean = [c.lower() for c in s if c.isalnum()]

        def ok(l: int, r: int) -> bool:
            while l < r:
                if clean[l] != clean[r]:
                    return False
                l += 1
                r -= 1
            return True

        return ok(0, len(clean) - 1)

    def isPalindrome(self, s: str) -> bool:
        """Approach 3: Optimal in-place two pointers. Time O(n), Space O(1)."""
        l, r = 0, len(s) - 1
        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
            while l < r and not s[r].isalnum():
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True


if __name__ == "__main__":
    sol = Solution()
    for s, exp in (("A man, a plan, a canal: Panama", True), ("race a car", False), (" ", True)):
        assert sol.isPalindrome_clean(s) == exp
        assert sol.isPalindrome_rec(s) == exp
        assert sol.isPalindrome(s) == exp
    print("125: all tests passed!")
