# 34. Find First and Last Position of Element in Sorted Array

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2334-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc34_3d.svg" alt="3D visual solution for #34 Find First and Last Position of Element in Sorted Array" width="100%" />
</p>

- **LeetCode Link:** [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)
- **Topics:** Array, Binary Search
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> `lower_bound(target)` finds the first index `>= target`; `lower_bound(target + 1) - 1` finds the last index `== target`.

### How the Optimal Approach Works
Run half-open binary search `[lo, hi)` twice. If `l == n` or `nums[l] != target`, target is absent (`[-1, -1]`).

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `searchRange_linear()`
- Approach 1: Linear scan. Time O(n), Space O(1).

### Approach 2 — `searchRange_bisect()`
- Approach 2: bisect_left + bisect_right. Time O(log n), Space O(1).

### Approach 3 — `searchRange()` ⭐ Optimal
- Approach 3: Custom lower_bound binary search. Time O(log n), Space O(1).

---

## Pseudocode

```text
l = lowerBound(nums, target)
IF l == len(nums) OR nums[l] != target: RETURN [-1, -1]
r = lowerBound(nums, target + 1) - 1
RETURN [l, r]
```

---

## Dry Run Example

> [!TIP]
> `[5,7,7,8,8,10], target=8` → `lb(8)=3`, `lb(9)-1=4` → `[3, 4]`.

---

## Edge Cases & Pitfalls

Empty array `[]`; target missing; single occurrence `[8]` → `[0, 0]`.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Linear scan | `O(n)` | `O(1)` |
| 2. bisect_left/right | `O(log n)` | `O(1)` |
| 3. Custom lower_bound | **`O(log n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
