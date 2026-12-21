# 3737. Count Subarrays With Majority Element I

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%233737-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc3737_3d.svg" alt="3D visual solution for #3737 Count Subarrays With Majority Element I" width="100%" />
</p>

- **LeetCode Link:** [Count Subarrays With Majority Element I](https://leetcode.com/problems/count-subarrays-with-majority-element-i/)
- **Topics:** Array, Hash Table, Divide and Conquer, Segment Tree, Merge Sort, Counting, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Map `target → +1` and everything else `→ -1`. A subarray has strict majority iff its prefix sum strictly rises (`pref[l] < pref[r+1]`).

### How the Optimal Approach Works
Because `pref` only ever changes by **`+1` or `-1`**, update a running `less` counter (how many prior prefixes are strictly `< pref`) in **`O(1)` per element**!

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
- Approach 1: Brute force. Time O(n^2), Space O(1).

### Approach 2 — `countMajoritySubarrays_merge()`
- Approach 2: Prefix sums + Merge-Sort pair counting. Time O(n log n), Space O(n).

### Approach 3 — `countMajoritySubarrays()` ⭐ Optimal
- Approach 3: Optimal O(n) running `less` counter. Time O(n), Space O(n).

---

## Pseudocode

```text
FUNCTION countMajoritySubarrays(nums, target):
  Map target -> +1, others -> -1
  Maintain freq[pref] and running count `less` of prior prefixes < pref
  Update in O(1) per element because pref shifts by exactly ±1
```

---

## Dry Run Example

> [!TIP]
> `[1,2,2,3], target=2` → 5 valid subarrays: `[2],[2],[2,2],[1,2,2],[2,2,3]`.

---

## Edge Cases & Pitfalls

Target absent (`[1,2,3], target=4`) → `0`; remember initial `freq[0] = 1` for subarrays starting at index `0`!

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(1)` |
| 2. Merge-Sort pairs | `O(n log n)` | `O(n)` |
| 3. Running `less` counter | **`O(n)`** | `O(n)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
