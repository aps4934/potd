# 1732. Find the Highest Altitude

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--19-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Find the Highest Altitude](https://leetcode.com/problems/find-the-highest-altitude/)
- **Topics:** Array, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/1732-find-the-highest-altitude/`](../../array/1732-find-the-highest-altitude/)
  - [`topics/prefix-sum/1732-find-the-highest-altitude/`](../../prefix-sum/1732-find-the-highest-altitude/)

<p align="center">
  <img src="assets/lc1732_3d.svg" alt="3D visual solution for #1732 Find the Highest Altitude" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Starting from altitude `0`, accumulate `gain[i]` step by step and return the maximum prefix sum reached.

---

## Pseudocode

```text
FUNCTION largestAltitude(gain):
  alt = 0; best = 0
  FOR g IN gain:
    alt = alt + g
    best = MAX(best, alt)
  RETURN best
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Prefix array | `O(n)` | `O(n)` |
| 2. Generator accumulate | `O(n)` | `O(1)` |
| 3. Running max sum | `O(n)` | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
