# 33. Search in Rotated Sorted Array

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc33_3d.svg" alt="3D visual solution for #33 Search in Rotated Sorted Array" width="100%" />
</p>

- **LeetCode:** [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)
- **Topics:** Array, Binary Search
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

At every `mid`, at least **one half** (`[lo..mid]` or `[mid..hi]`) is strictly sorted — check if `target` lies inside it.

---

## Pseudocode

```text
WHILE lo <= hi:
  mid = lo + (hi - lo) / 2
  IF nums[mid] == target: RETURN mid
  IF nums[lo] <= nums[mid]:  // left half sorted
    IF nums[lo] <= target < nums[mid]: hi = mid - 1 ELSE: lo = mid + 1
  ELSE:                      // right half sorted
    IF nums[mid] < target <= nums[hi]: lo = mid + 1 ELSE: hi = mid - 1
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Linear scan | `O(n)` | `O(1)` |
| 2. Pivot + Binary Search | `O(log n)` | `O(1)` |
| 3. One-pass Binary Search | **`O(log n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
