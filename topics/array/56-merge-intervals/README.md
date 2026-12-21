# 56. Merge Intervals

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc56_3d.svg" alt="3D visual solution for #56 Merge Intervals" width="100%" />
</p>

- **LeetCode:** [Merge Intervals](https://leetcode.com/problems/merge-intervals/)
- **Topics:** Array, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Sort intervals by start time and merge whenever `next.start <= current.end`.

---

## Pseudocode

```text
SORT intervals BY start ASC
merged = [intervals[0]]
FOR (s, e) IN intervals[1:]:
  IF s <= merged.last.end: merged.last.end = MAX(merged.last.end, e)
  ELSE: merged.append([s, e])
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Sort + sweep | `O(n log n)` | `O(n)` |
| 2. Event sweep-line | `O(n log n)` | `O(n)` |
| 3. In-place sort merge | `O(n log n)` | `O(1)` extra |

---

## Run Tests Locally

```bash
python3 solution.py
```
