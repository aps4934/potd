# 11. Container With Most Water

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc11_3d.svg" alt="3D visual solution for #11 Container With Most Water" width="100%" />
</p>

- **LeetCode:** [Container With Most Water](https://leetcode.com/problems/container-with-most-water/)
- **Topics:** Array, Two Pointers, Greedy
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Move the **shorter** pointer inward at each step — keeping the taller wall gives the only chance of a larger area.

---

## Pseudocode

```text
l=0, r=n-1, best=0
WHILE l < r:
  best = MAX(best, (r - l) * MIN(h[l], h[r]))
  IF h[l] < h[r]: l++ ELSE: r--
RETURN best
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(1)` |
| 2. Pruned Two Pointers | `O(n)` | `O(1)` |
| 3. Greedy Two Pointers | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
