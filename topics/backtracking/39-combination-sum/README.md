# 39. Combination Sum

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc39_3d.svg" alt="3D visual solution for #39 Combination Sum" width="100%" />
</p>

- **LeetCode:** [Combination Sum](https://leetcode.com/problems/combination-sum/)
- **Topics:** Array, Backtracking
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Unlimited reuse of candidates — sort and prune immediately whenever `candidates[i] > remaining`.

---

## Pseudocode

```text
SORT candidates
FUNCTION bt(start, rem, path):
  IF rem == 0: record copy(path); RETURN
  FOR i FROM start TO n - 1:
    IF candidates[i] > rem: BREAK
    path.push(candidates[i])
    bt(i, rem - candidates[i], path)  // reuse i!
    path.pop()
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Take/Skip DFS | Exponential | `O(T)` |
| 2. Unbounded DP | `O(n·T·#sol)` | `O(T·#sol)` |
| 3. Pruned Backtracking | Exponential (pruned) | `O(T)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
