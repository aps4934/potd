# 78. Subsets

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc78_3d.svg" alt="3D visual solution for #78 Subsets" width="100%" />
</p>

- **LeetCode:** [Subsets](https://leetcode.com/problems/subsets/)
- **Topics:** Array, Backtracking, Bit Manipulation
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Generate the entire power set (`2^n` subsets) via backtracking, iterative doubling, or **`0..2^n-1` bitmasks**.

---

## Pseudocode

```text
FOR mask FROM 0 TO (1 << n) - 1:
  subset = [nums[i] for i in 0..n-1 if (mask >> i) & 1]
  res.append(subset)
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Backtracking | `O(n · 2^n)` | `O(n)` |
| 2. Iterative doubling | `O(n · 2^n)` | `O(n · 2^n)` |
| 3. Bitmask loop | **`O(n · 2^n)`** | **`O(1)`** aux |

---

## Run Tests Locally

```bash
python3 solution.py
```
