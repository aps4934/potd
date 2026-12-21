# 1288. Remove Covered Intervals

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--07--06-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/)
- **Topics:** Array, Sorting
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/1288-remove-covered-intervals/`](../../array/1288-remove-covered-intervals/)
  - [`topics/sorting/1288-remove-covered-intervals/`](../../sorting/1288-remove-covered-intervals/)

<p align="center">
  <img src="assets/lc1288_3d.svg" alt="3D visual solution for #1288 Remove Covered Intervals" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Count how many intervals remain after removing every interval `[a, b]` covered by another `[c, d]` (`c <= a` and `b <= d`).

---

## Pseudocode

```text
FUNCTION removeCoveredIntervals(intervals):
  SORT intervals BY start ASC, end DESC
  kept = 0; maxEnd = -INF
  FOR (start, end) IN intervals:
    IF end > maxEnd:
      kept = kept + 1
      maxEnd = end
  RETURN kept
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(1)` |
| 2. Sort + explicit ties | `O(n log n)` | `O(n)` |
| 3. Sort (start ASC, end DESC) | `O(n log n)` | `O(1)` extra |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
