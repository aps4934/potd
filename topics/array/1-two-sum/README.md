# 1. Two Sum

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1_3d.svg" alt="3D visual solution for #1 Two Sum" width="100%" />
</p>

- **LeetCode:** [Two Sum](https://leetcode.com/problems/two-sum/)
- **Topics:** Array, Hash Table
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Find two distinct indices whose values sum to `target`. One-pass Hash Map finds the complement `target - x` in `O(1)` average time.

---

## Pseudocode

```text
seen = {}
FOR i, x IN enumerate(nums):
  IF (target - x) IN seen: RETURN [seen[target - x], i]
  seen[x] = i
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(1)` |
| 2. Sort + Two Pointers | `O(n log n)` | `O(n)` |
| 3. Hash Map | **`O(n)`** | `O(n)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
