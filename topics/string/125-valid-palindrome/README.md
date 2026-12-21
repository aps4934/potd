# 125. Valid Palindrome

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc125_3d.svg" alt="3D visual solution for #125 Valid Palindrome" width="100%" />
</p>

- **LeetCode:** [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)
- **Topics:** Two Pointers, String
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Ignore non-alphanumeric chars and compare case-insensitively with opposite-end two pointers in `O(1)` space.

---

## Pseudocode

```text
l = 0; r = len(s) - 1
WHILE l < r:
  SKIP non-alnum at l, r
  IF lower(s[l]) != lower(s[r]): RETURN FALSE
  l++; r--
RETURN TRUE
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Filter + slice | `O(n)` | `O(n)` |
| 2. Filtered pointer check | `O(n)` | `O(n)` |
| 3. In-place two pointers | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
