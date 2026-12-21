# 704. Binary Search

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc704_3d.svg" alt="3D visual solution for #704 Binary Search" width="100%" />
</p>

- **LeetCode:** [Binary Search](https://leetcode.com/problems/binary-search/)
- **Topics:** Array, Binary Search
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Classic divide-and-conquer lookup on a sorted array — halves the interval every step in **`O(log n)`**.

---

## Pseudocode

```text
lo = 0; hi = n - 1
WHILE lo <= hi:
  mid = lo + (hi - lo) / 2
  IF nums[mid] == target: RETURN mid
  IF nums[mid] < target: lo = mid + 1 ELSE: hi = mid - 1
RETURN -1
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Recursive | `O(log n)` | `O(log n)` |
| 2. bisect_left | `O(log n)` | `O(1)` |
| 3. Iterative | **`O(log n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
