# 238. Product of Array Except Self

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc238_3d.svg" alt="3D visual solution for #238 Product of Array Except Self" width="100%" />
</p>

- **LeetCode:** [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)
- **Topics:** Array, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Multiply the product of all elements to the **left** of `i` by the product of all elements to the **right** — zero division needed!

---

## Pseudocode

```text
pref = 1
FOR i = 0..n-1: ans[i] = pref; pref *= nums[i]
suf = 1
FOR i = n-1..0: ans[i] *= suf; suf *= nums[i]
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Prefix/Suffix arrays | `O(n)` | `O(n)` |
| 2. Zero-count split | `O(n)` | `O(1)` extra |
| 3. Two-pass in-place | **`O(n)`** | **`O(1)`** extra |

---

## Run Tests Locally

```bash
python3 solution.py
```
