# 3754. Concatenate Non-Zero Digits and Multiply by Sum I

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--07--07-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Concatenate Non-Zero Digits and Multiply by Sum I](https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-i/)
- **Topics:** Math
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/math/3754-concatenate-non-zero-digits-and-multiply-by-sum-i/`](../../math/3754-concatenate-non-zero-digits-and-multiply-by-sum-i/)

<p align="center">
  <img src="assets/lc3754_3d.svg" alt="3D visual solution for #3754 Concatenate Non-Zero Digits and Multiply by Sum I" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Extract all non-zero digits of `n` in original order to form `x`, sum its digits into `s`, and return `x * s`.

---

## Pseudocode

```text
FUNCTION sumAndMultiply(n):
  x = 0; place = 1; s = 0
  WHILE n > 0:
    d = n MOD 10
    IF d != 0:
      x = x + d * place
      place = place * 10
      s = s + d
    n = n DIV 10
  RETURN x * s
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. String filter | `O(d)` | `O(d)` |
| 2. Digit stack | `O(d)` | `O(d)` |
| 3. Place-value math | `O(d)` | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
