# 3739. Count Subarrays With Majority Element II

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%233739-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc3739_3d.svg" alt="3D visual solution for #3739 Count Subarrays With Majority Element II" width="100%" />
</p>

- **LeetCode Link:** [Count Subarrays With Majority Element II](https://leetcode.com/problems/count-subarrays-with-majority-element-ii/)
- **Topics:** Array, Hash Table, Divide and Conquer, Segment Tree, Merge Sort, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Exact same mathematical reduction as #3737 — the `O(n)` running `less` counter eliminates both BIT and Merge Sort!

### How the Optimal Approach Works
When moving `pref -> pref + 1`, all elements equal to old `pref` become strictly smaller (`less += freq[pref]`). When moving `pref -> pref - 1`, old `pref - 1` drops out (`less -= freq[pref - 1]`).

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `countMajoritySubarrays_brute()`
- Approach 1: Brute force subarray count. Time O(n^2), Space O(1).

### Approach 2 — `countMajoritySubarrays_bit()`
- Approach 2: Prefix sum + Fenwick Tree (BIT). Time O(n log n), Space O(n).

### Approach 3 — `countMajoritySubarrays()` ⭐ Optimal
- Approach 3: Optimal O(n) running `less` counter using ±1 prefix step. Time O(n), Space O(n).

---

## Pseudocode

```text
FUNCTION countMajoritySubarrays(nums, target):
  pref = 0; less = 0; ans = 0
  freq[0] = 1
  FOR x IN nums:
    IF x == target:
      less = less + freq[pref]
      pref = pref + 1
    ELSE:
      pref = pref - 1
      less = less - freq[pref]
    ans = ans + less
    freq[pref] = freq[pref] + 1
  RETURN ans
```

---

## Dry Run Example

> [!TIP]
> `[2,1,2,1,2], target=2` → valid subarrays count = `6`.

---

## Edge Cases & Pitfalls

Offset array index by `n + 1` so negative prefix sums stay non-negative in both Python and C11.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(1)` |
| 2. Prefix + Fenwick Tree | `O(n log n)` | `O(n)` |
| 3. Running `less` counter | **`O(n)`** | `O(n)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
