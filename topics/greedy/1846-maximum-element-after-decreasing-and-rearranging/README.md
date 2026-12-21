# 1846. Maximum Element After Decreasing and Rearranging

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231846-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1846_3d.svg" alt="3D visual solution for #1846 Maximum Element After Decreasing and Rearranging" width="100%" />
</p>

- **LeetCode Link:** [Maximum Element After Decreasing and Rearranging](https://leetcode.com/problems/maximum-element-after-decreasing-and-rearranging/)
- **Topics:** Array, Greedy, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Sorted elements can only step up by at most `+1` — capping values at `n` turns sorting into `O(n)` counting buckets!

### How the Optimal Approach Works
Bucket `min(x, n)` into `cnt[1..n]`. Sweep `v = 1..n` maintaining `ans = min(ans + cnt[v], v)`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `maximumElementAfterDecrementingAndRearranging_sort()`
- Approach 1: Sort + clamp adjacent gap. Time O(n log n), Space O(n).

### Approach 2 — `maximumElementAfterDecrementingAndRearranging_greedy()`
- Approach 2: Sort + single running answer. Time O(n log n), Space O(1) extra.

### Approach 3 — `maximumElementAfterDecrementingAndRearranging()` ⭐ Optimal
- Approach 3: Optimal O(n) counting bucket sweep. Time O(n), Space O(n).

---

## Pseudocode

```text
FUNCTION maxElem(arr):
  n = len(arr)
  cnt[1..n] = 0
  FOR x IN arr: cnt[MIN(x, n)]++
  ans = 0
  FOR v FROM 1 TO n:
    ans = MIN(ans + cnt[v], v)
  RETURN ans
```

---

## Dry Run Example

> [!TIP]
> `[100, 1, 1000]` → rearranged & clamped to `[1, 2, 3]` → max is `3`.

---

## Edge Cases & Pitfalls

Duplicates fill intermediate steps (`[2,2,1,2,1]` → `[1,1,2,2,2]` → `2`).

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Sort + clamp | `O(n log n)` | `O(n)` |
| 2. Sort + running ans | `O(n log n)` | `O(1)` extra |
| 3. Counting buckets | **`O(n)`** | `O(n)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
