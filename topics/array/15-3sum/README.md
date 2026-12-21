# 15. 3Sum

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2315-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc15_3d.svg" alt="3D visual solution for #15 3Sum" width="100%" />
</p>

- **LeetCode Link:** [3Sum](https://leetcode.com/problems/3sum/)
- **Topics:** Array, Two Pointers, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Sorting puts duplicates adjacent and lets two pointers solve the inner 2Sum in O(n) without a hash set.

### How the Optimal Approach Works
Fix `s[i]` (break early once `s[i] > 0`, skip `s[i] == s[i-1]`), then sweep `l, r` skipping duplicates after each hit.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `threeSum_brute()`
- Approach 1: Brute force with set deduplication. Time O(n^3), Space O(n).

### Approach 2 — `threeSum_hash()`
- Approach 2: Sort + inner hash set. Time O(n^2), Space O(n).

### Approach 3 — `threeSum()` ⭐ Optimal
- Approach 3: Optimal sort + two pointers. Time O(n^2), Space O(1) extra.

---

## Pseudocode

```text
SORT nums
FOR i = 0..n-3:
  IF i > 0 AND nums[i] == nums[i-1]: CONTINUE
  l = i+1; r = n-1
  WHILE l < r: compare nums[i]+nums[l]+nums[r] vs 0, skip dupes
```

---

## Dry Run Example

> [!TIP]
> `[-1,0,1,2,-1,-4]` sorted `[-4,-1,-1,0,1,2]` → finds `[-1,-1,2]` and `[-1,0,1]`.

---

## Edge Cases & Pitfalls

All zeros `[0,0,0]` → `[[0,0,0]]`; no valid triplet; duplicate skipping on ALL 3 indices `i, l, r`.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^3)` | `O(n)` |
| 2. Sort + Hash Set | `O(n^2)` | `O(n)` |
| 3. Sort + Two Pointers | **`O(n^2)`** | **`O(1)`** extra |

---

## Run Tests Locally

```bash
python3 solution.py
```
