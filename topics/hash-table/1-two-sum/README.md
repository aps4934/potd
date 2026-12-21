# 1. Two Sum

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1_3d.svg" alt="3D visual solution for #1 Two Sum" width="100%" />
</p>

- **LeetCode Link:** [Two Sum](https://leetcode.com/problems/two-sum/)
- **Topics:** Array, Hash Table
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Hash Map complement lookup turns O(n²) scanning into a single O(n) pass.

### How the Optimal Approach Works
Store `{value: index}` as you iterate; before inserting `x`, check if `target - x` already exists.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `twoSum_brute()`
- Approach 1: Pairwise check. Time O(n^2), Space O(1).

### Approach 2 — `twoSum_sort()`
- Approach 2: Sort (val, idx) + two pointers. Time O(n log n), Space O(n).

### Approach 3 — `twoSum()` ⭐ Optimal
- Approach 3: One-pass hash map complement lookup. Time O(n), Space O(n).

---

## Pseudocode

```text
seen = {}
FOR i, x IN enumerate(nums):
  IF (target - x) IN seen: RETURN [seen[target - x], i]
  seen[x] = i
```

---

## Dry Run Example

> [!TIP]
> nums = [2, 7, 11, 15], target = 9 → at `i=1 (7)`, `comp=2` is in map at `0` → return `[0, 1]`.

---

## Edge Cases & Pitfalls

Duplicate values like `[3, 3], target=6` (check *before* inserting `nums[i]` so you don't reuse the same index!); negative numbers.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(1)` |
| 2. Sort + Two Pointers | `O(n log n)` | `O(n)` |
| 3. Hash Map | **`O(n)`** | `O(n)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
