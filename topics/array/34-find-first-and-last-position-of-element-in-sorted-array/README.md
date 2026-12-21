# 34. Find First and Last Position of Element in Sorted Array

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc34_3d.svg" alt="3D visual solution for #34 Find First and Last Position of Element in Sorted Array" width="100%" />
</p>

- **LeetCode:** [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)
- **Topics:** Array, Binary Search
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Run **lower_bound(target)** and **lower_bound(target + 1) - 1** to pinpoint both ends in `O(log n)`!

---

## Pseudocode

```text
l = lowerBound(nums, target)
IF l == len(nums) OR nums[l] != target: RETURN [-1, -1]
r = lowerBound(nums, target + 1) - 1
RETURN [l, r]
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Linear scan | `O(n)` | `O(1)` |
| 2. bisect_left/right | `O(log n)` | `O(1)` |
| 3. Custom lower_bound | **`O(log n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
