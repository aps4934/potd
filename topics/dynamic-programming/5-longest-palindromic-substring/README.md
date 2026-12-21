# 5. Longest Palindromic Substring

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc5_3d.svg" alt="3D visual solution for #5 Longest Palindromic Substring" width="100%" />
</p>

- **LeetCode:** [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)
- **Topics:** Two Pointers, String, Dynamic Programming
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Expand around every odd/even center `(i, i)` and `(i, i+1)` in `O(n^2)` time and `O(1)` space — or use **Manacher's** in **`O(n)`**!

---

## Pseudocode

```text
Transform s -> '^#' + '#'.join(s) + '#$'
Maintain rightmost palindrome [center, right]
Expand mirror radius p[i] -> return longest slice
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. 2D DP | `O(n^2)` | `O(n^2)` |
| 2. Expand Center | `O(n^2)` | `O(1)` |
| 3. Manacher's | **`O(n)`** | `O(n)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
