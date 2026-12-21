# 3699. Number of ZigZag Arrays I

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--23-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Number of ZigZag Arrays I](https://leetcode.com/problems/number-of-zigzag-arrays-i/)
- **Topics:** Dynamic Programming, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/dynamic-programming/3699-number-of-zigzag-arrays-i/`](../../dynamic-programming/3699-number-of-zigzag-arrays-i/)
  - [`topics/prefix-sum/3699-number-of-zigzag-arrays-i/`](../../prefix-sum/3699-number-of-zigzag-arrays-i/)

<p align="center">
  <img src="assets/lc3699_3d.svg" alt="3D visual solution for #3699 Number of ZigZag Arrays I" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Count length-`n` ZigZag arrays in `[l, r]` (`m = r - l + 1`) using prefix-sum DP in **`O(n · m)`** time and **`O(m)`** space.

---

## Pseudocode

```text
FUNCTION zigZagArrays(n, l, r):
  m = r - l + 1
  up[0..m-1] = 1   // ending with an upward step
  REPEAT n - 1 TIMES:
    Compute suffix sums of up[]
    new_up[v] = sum(up[j] for j >= m - v)
    up = new_up
  RETURN (2 * sum(up)) MOD (10^9 + 7)
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Backtracking DFS | Exponential | `O(n)` |
| 2. Explicit up/down Prefix DP | `O(n · m)` | `O(m)` |
| 3. Symmetry-reduced Prefix DP | `O(n · m)` | `O(m)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
