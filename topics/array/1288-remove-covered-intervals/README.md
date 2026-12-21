# 1288. Remove Covered Intervals

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231288-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1288_3d.svg" alt="3D visual solution for #1288 Remove Covered Intervals" width="100%" />
</p>

- **LeetCode Link:** [Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/)
- **Topics:** Array, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Sorting by `(start ASC, end DESC)` guarantees no later interval can ever cover an earlier one with the same start!

### How the Optimal Approach Works
Simply track `max_end` seen so far; an interval survives iff its `end > max_end`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `removeCoveredIntervals_brute()`
- Approach 1: Pairwise comparison. Time O(n^2), Space O(1).

### Approach 2 — `removeCoveredIntervals_track_prev()`
- Approach 2: Sort by start ASC, handle ties explicitly. Time O(n log n), Space O(n).

### Approach 3 — `removeCoveredIntervals()` ⭐ Optimal
- Approach 3: Optimal sort (start ASC, end DESC) + maxEnd sweep. Time O(n log n), Space O(1) extra.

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

## Dry Run Example

> [!TIP]
> `[[1,4],[3,6],[2,8]]` sorted `[[1,4],[2,8],[3,6]]` → keeps `[1,4]` and `[2,8]`, drops `[3,6]` → `2`.

---

## Edge Cases & Pitfalls

Equal start times `[[1,2],[1,4]]` — sorting `end DESC` puts `[1,4]` first so `[1,2]` is properly covered!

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
