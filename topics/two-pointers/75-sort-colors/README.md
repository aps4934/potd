# 75. Sort Colors

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc75_3d.svg" alt="3D visual solution for #75 Sort Colors" width="100%" />
</p>

- **LeetCode:** [Sort Colors](https://leetcode.com/problems/sort-colors/)
- **Topics:** Array, Two Pointers, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

**Dutch National Flag (3-way partition):** single pass with `lo, mid, hi` sorts `0, 1, 2` in-place in `O(n)` time, `O(1)` space!

---

## Pseudocode

```text
lo = mid = 0; hi = n - 1
WHILE mid <= hi:
  IF a[mid] == 0: swap(a[lo++], a[mid++])
  ELSE IF a[mid] == 1: mid++
  ELSE: swap(a[mid], a[hi--])
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Counting sort (2-pass) | `O(n)` | `O(1)` |
| 2. Built-in sort | `O(n log n)` | `O(n)` |
| 3. Dutch National Flag (1-pass) | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
