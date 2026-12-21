# 56. Merge Intervals

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2356-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc56_3d.svg" alt="3D visual solution for #56 Merge Intervals" width="100%" />
</p>

- **LeetCode Link:** [Merge Intervals](https://leetcode.com/problems/merge-intervals/)
- **Topics:** Array, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Once intervals are sorted by `start`, overlapping intervals are always consecutive.

### How the Optimal Approach Works
Compare `next.start <= cur.end`. If overlapping, extend `cur.end = max(cur.end, next.end)`; else emit a new interval.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `merge_sort_sweep()`
- Approach 1: Sort by start + output merge list. Time O(n log n), Space O(n).

### Approach 2 — `merge_events()`
- Approach 2: Sweep-line events (+1 start, -1 end). Time O(n log n), Space O(n).

### Approach 3 — `merge()` ⭐ Optimal
- Approach 3: In-place pointer merge after sort. Time O(n log n), Space O(1) extra.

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

## Dry Run Example

> [!TIP]
> `[[1,3],[2,6],[8,10],[15,18]]` → merges `[1,3]` and `[2,6]` into `[1,6]`.

---

## Edge Cases & Pitfalls

Touching endpoints `[1,4]` and `[4,5]` DO merge (`<=`); fully contained `[1,10]` and `[2,3]` keep `end=10`.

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
