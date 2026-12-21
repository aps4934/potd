# 1358. Number of Substrings Containing All Three Characters

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--30-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Number of Substrings Containing All Three Characters](https://leetcode.com/problems/number-of-substrings-containing-all-three-characters/)
- **Topics:** Hash Table, String, Sliding Window
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/hash-table/1358-number-of-substrings-containing-all-three-characters/`](../../hash-table/1358-number-of-substrings-containing-all-three-characters/)
  - [`topics/string/1358-number-of-substrings-containing-all-three-characters/`](../../string/1358-number-of-substrings-containing-all-three-characters/)
  - [`topics/sliding-window/1358-number-of-substrings-containing-all-three-characters/`](../../sliding-window/1358-number-of-substrings-containing-all-three-characters/)

<p align="center">
  <img src="assets/lc1358_3d.svg" alt="3D visual solution for #1358 Number of Substrings Containing All Three Characters" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Count substrings of `'a'..'c'` containing at least one `'a'`, one `'b'`, and one `'c'` using `O(n)` sliding window or last-seen index tracking.

---

## Pseudocode

```text
FUNCTION numberOfSubstrings(s):
  last = [-1, -1, -1]; ans = 0
  FOR i FROM 0 TO len(s) - 1:
    last[s[i] - 'a'] = i
    ans = ans + (1 + MIN(last[0], last[1], last[2]))
  RETURN ans
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute force w/ bitmask | `O(n^2)` | `O(1)` |
| 2. Sliding window | `O(n)` | `O(1)` |
| 3. Last-seen index | `O(n)` | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
