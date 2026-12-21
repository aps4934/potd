# 209. Minimum Size Subarray Sum

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%23209-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc209_3d.svg" alt="3D visual solution for #209 Minimum Size Subarray Sum" width="100%" />
</p>

- **LeetCode Link:** [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)
- **Topics:** Array, Binary Search, Sliding Window, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Because all numbers are strictly positive, expanding `r` raises the sum and shrinking `l` lowers it monotonically.

### How the Optimal Approach Works
Extend `r` right, adding `nums[r]`. While `sum >= target`, record `r - l + 1` and subtract `nums[l++]`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `minSubArrayLen_brute()`
- Approach 1: Brute force. Time O(n^2), Space O(1).

### Approach 2 — `minSubArrayLen_bsearch()`
- Approach 2: Prefix sum + Binary Search. Time O(n log n), Space O(n).

### Approach 3 — `minSubArrayLen()` ⭐ Optimal
- Approach 3: Optimal O(n) sliding window. Time O(n), Space O(1).

---

## Pseudocode

```text
l=0; s=0; best=INF
FOR r=0..n-1:
  s += nums[r]
  WHILE s >= target:
    best = MIN(best, r - l + 1); s -= nums[l]; l++
RETURN 0 IF best==INF ELSE best
```

---

## Dry Run Example

> [!TIP]
> `target=7, [2,3,1,2,4,3]` → shrinks to `[4,3]` of length `2`.

---

## Edge Cases & Pitfalls

No valid subarray → return `0`; single element `>= target` → length `1`.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(1)` |
| 2. Prefix + Binary Search | `O(n log n)` | `O(n)` |
| 3. Sliding Window | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
