# 46. Permutations

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc46_3d.svg" alt="3D visual solution for #46 Permutations" width="100%" />
</p>

- **LeetCode:** [Permutations](https://leetcode.com/problems/permutations/)
- **Topics:** Array, Backtracking
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Generate all `n!` orderings of distinct integers via in-place swapping, `used[]` backtracking, or iterative insertion.

---

## Pseudocode

```text
FUNCTION bt(idx):
  IF idx == n: record copy(nums); RETURN
  FOR i FROM idx TO n - 1:
    SWAP(nums[idx], nums[i])
    bt(idx + 1)
    SWAP(nums[idx], nums[i])
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. used[] backtracking | `O(n · n!)` | `O(n)` |
| 2. Iterative insert | `O(n · n!)` | `O(n · n!)` |
| 3. In-place swap | **`O(n · n!)`** | **`O(n)`** aux |

---

## Run Tests Locally

```bash
python3 solution.py
```
