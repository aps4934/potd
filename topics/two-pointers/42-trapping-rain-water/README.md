# 42. Trapping Rain Water

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc42_3d.svg" alt="3D visual solution for #42 Trapping Rain Water" width="100%" />
</p>

- **LeetCode:** [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)
- **Topics:** Array, Two Pointers, Dynamic Programming, Stack, Monotonic Stack
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Water trapped above bar `i` is `min(maxLeft[i], maxRight[i]) - height[i]`. Two pointers achieve **`O(n)` time and `O(1)` space**!

---

## Pseudocode

```text
l=0, r=n-1, lMax=0, rMax=0, water=0
WHILE l < r:
  IF h[l] < h[r]:
    lMax = MAX(lMax, h[l]); water += lMax - h[l]; l++
  ELSE:
    rMax = MAX(rMax, h[r]); water += rMax - h[r]; r--
RETURN water
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Prefix/Suffix DP | `O(n)` | `O(n)` |
| 2. Monotonic Stack | `O(n)` | `O(n)` |
| 3. Two Pointers | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
