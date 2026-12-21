# 209. Minimum Size Subarray Sum

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc209_3d.svg" alt="3D visual solution for #209 Minimum Size Subarray Sum" width="100%" />
</p>

- **LeetCode:** [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)
- **Topics:** Array, Binary Search, Sliding Window, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

All elements are positive, so shrinking the sliding window whenever `sum >= target` finds the shortest subarray in **`O(n)`**.

---

## Pseudocode

```text
l=0; s=0; best=INF
FOR r=0..n-1:
  s += nums[r]
  WHILE s >= target:
    best = MIN(best, r - l + 1); s -= nums[l]; l++
RETURN 0 IF best==INF ELSE best
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(1)` |
| 2. Prefix + Binary Search | `O(n log n)` | `O(n)` |
| 3. Sliding Window | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
