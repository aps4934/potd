# 3700. Number of ZigZag Arrays II

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--24-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Number of ZigZag Arrays II](https://leetcode.com/problems/number-of-zigzag-arrays-ii/)
- **Topics:** Math, Dynamic Programming
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/math/3700-number-of-zigzag-arrays-ii/`](../../math/3700-number-of-zigzag-arrays-ii/)
  - [`topics/dynamic-programming/3700-number-of-zigzag-arrays-ii/`](../../dynamic-programming/3700-number-of-zigzag-arrays-ii/)

<p align="center">
  <img src="assets/lc3700_3d.svg" alt="3D visual solution for #3700 Number of ZigZag Arrays II" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Count length-`n` arrays in `[l, r]` with no equal neighbors and no 3-term monotonic triple. By symmetry, `up_next[v] = sum(up[j] for v + j >= m)` — solved via **matrix exponentiation** in `O(m^3 log n)`!

---

## Pseudocode

```text
FUNCTION zigZagArrays(n, l, r):
  m = r - l + 1
  IF n == 1: RETURN m
  Build m x m matrix M where M[v][j] = 1 iff (v + j >= m)
  vec = M^(n - 1) * [1, 1, ..., 1]^T
  RETURN (2 * sum(vec)) MOD (10^9 + 7)
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Direct 2D DP | `O(n · m^2)` | `O(m)` |
| 2. Symmetry + Prefix DP | `O(n · m)` | `O(m)` |
| 3. Matrix Exponentiation | **`O(m^3 log n)`** | `O(m^2)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
