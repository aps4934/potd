# 33. Search in Rotated Sorted Array

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2333-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc33_3d.svg" alt="3D visual solution for #33 Search in Rotated Sorted Array" width="100%" />
</p>

- **LeetCode Link:** [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)
- **Topics:** Array, Binary Search
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Splitting a rotated sorted array at `mid` always leaves at least one half completely sorted.

### How the Optimal Approach Works
Check if `nums[lo] <= nums[mid]` (left sorted) or right sorted. Only move into the sorted half when `target` lies inside its bounds.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `search_linear()`
- Approach 1: Linear scan. Time O(n), Space O(1).

### Approach 2 — `search_pivot()`
- Approach 2: Find rotation pivot, then binary search. Time O(log n), Space O(1).

### Approach 3 — `search()` ⭐ Optimal
- Approach 3: Optimal single-pass binary search. Time O(log n), Space O(1).

---

## Pseudocode

```text
WHILE lo <= hi:
  mid = lo + (hi - lo) / 2
  IF nums[mid] == target: RETURN mid
  IF nums[lo] <= nums[mid]:  // left half sorted
    IF nums[lo] <= target < nums[mid]: hi = mid - 1 ELSE: lo = mid + 1
  ELSE:                      // right half sorted
    IF nums[mid] < target <= nums[hi]: lo = mid + 1 ELSE: hi = mid - 1
```

---

## Dry Run Example

> [!TIP]
> `[4,5,6,7,0,1,2], target=0` → left `[4..7]` sorted, `0` not in `[4..7]` → go right → index `4`.

---

## Edge Cases & Pitfalls

Single-element array `[1]`; `target` equals pivot; `nums[lo] <= nums[mid]` must use `<=` (not `<`) for 2-element slices!

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Linear scan | `O(n)` | `O(1)` |
| 2. Pivot + Binary Search | `O(log n)` | `O(1)` |
| 3. One-pass Binary Search | **`O(log n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
