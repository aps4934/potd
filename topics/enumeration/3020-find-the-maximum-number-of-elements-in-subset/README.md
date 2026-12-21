# 3020. Find the Maximum Number of Elements in Subset

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--27-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Find the Maximum Number of Elements in Subset](https://leetcode.com/problems/find-the-maximum-number-of-elements-in-subset/)
- **Topics:** Array, Hash Table, Enumeration
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/3020-find-the-maximum-number-of-elements-in-subset/`](../../array/3020-find-the-maximum-number-of-elements-in-subset/)
  - [`topics/hash-table/3020-find-the-maximum-number-of-elements-in-subset/`](../../hash-table/3020-find-the-maximum-number-of-elements-in-subset/)
  - [`topics/enumeration/3020-find-the-maximum-number-of-elements-in-subset/`](../../enumeration/3020-find-the-maximum-number-of-elements-in-subset/)

<p align="center">
  <img src="assets/lc3020_3d.svg" alt="3D visual solution for #3020 Find the Maximum Number of Elements in Subset" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Find the largest subset forming `[x, x^2, x^4, ..., x^k, ..., x^2, x]`. Special case `x == 1` takes the largest odd count of `1`s!

---

## Pseudocode

```text
FUNCTION maximumLength(nums):
  freq = Counter(nums)
  ans = freq[1] IF freq[1] odd ELSE MAX(0, freq[1] - 1)
  FOR x IN unique(nums) WHERE x != 1:
    cur = 0; v = x
    WHILE freq[v] >= 2:
      cur += 2; v = v * v
    IF freq[v] == 1: cur += 1
    ELSE: cur -= 1
    ans = MAX(ans, cur)
  RETURN ans
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Direct chain enum | `O(n log log M)` | `O(n)` |
| 2. Memoized chains | `O(n)` | `O(n)` |
| 3. Sorted + seen skip | `O(n log n)` | `O(n)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
