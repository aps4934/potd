from __future__ import annotations
from collections import Counter


class Solution:
    def isAnagram_sort(self, s: str, t: str) -> bool:
        """Approach 1: Sort both strings. Time O(n log n), Space O(n)."""
        return sorted(s) == sorted(t)

    def isAnagram_counter(self, s: str, t: str) -> bool:
        """Approach 2: Hash map Counter compare. Time O(n), Space O(Σ)."""
        return Counter(s) == Counter(t)

    def isAnagram(self, s: str, t: str) -> bool:
        """Approach 3: Fixed 26-bucket delta array. Time O(n), Space O(1)."""
        if len(s) != len(t):
            return False
        cnt = [0] * 26
        for a, b in zip(s, t):
            cnt[ord(a) - 97] += 1
            cnt[ord(b) - 97] -= 1
        return all(x == 0 for x in cnt)


if __name__ == "__main__":
    sol = Solution()
    for a, b, exp in (("anagram", "nagaram", True), ("rat", "car", False), ("a", "ab", False)):
        assert sol.isAnagram_sort(a, b) == exp
        assert sol.isAnagram_counter(a, b) == exp
        assert sol.isAnagram(a, b) == exp
    print("242: all tests passed!")
