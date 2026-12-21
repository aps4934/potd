# 15. 3Sum

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc15_3d.svg" alt="3D visual solution for #15 3Sum" width="100%" />
</p>

- **LeetCode:** [3Sum](https://leetcode.com/problems/3sum/)
- **Topics:** Array, Two Pointers, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Sort `nums`, fix `nums[i]` (skipping duplicates), and sweep opposite two pointers `l, r` for `-nums[i]` in **`O(n^2)`**.

---

## Pseudocode

```text
SORT nums
FOR i = 0..n-3:
  IF i > 0 AND nums[i] == nums[i-1]: CONTINUE
  l = i+1; r = n-1
  WHILE l < r: compare nums[i]+nums[l]+nums[r] vs 0, skip dupes
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^3)` | `O(n)` |
| 2. Sort + Hash Set | `O(n^2)` | `O(n)` |
| 3. Sort + Two Pointers | **`O(n^2)`** | **`O(1)`** extra |

---

## Run Tests Locally

```bash
python3 solution.py
```
