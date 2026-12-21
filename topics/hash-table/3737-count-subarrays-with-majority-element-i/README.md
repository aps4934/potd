# 3737. Count Subarrays With Majority Element I

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--25-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Count Subarrays With Majority Element I](https://leetcode.com/problems/count-subarrays-with-majority-element-i/)
- **Topics:** Array, Hash Table, Divide and Conquer, Segment Tree, Merge Sort, Counting, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/3737-count-subarrays-with-majority-element-i/`](../../array/3737-count-subarrays-with-majority-element-i/)
  - [`topics/hash-table/3737-count-subarrays-with-majority-element-i/`](../../hash-table/3737-count-subarrays-with-majority-element-i/)
  - [`topics/divide-and-conquer/3737-count-subarrays-with-majority-element-i/`](../../divide-and-conquer/3737-count-subarrays-with-majority-element-i/)
  - [`topics/segment-tree/3737-count-subarrays-with-majority-element-i/`](../../segment-tree/3737-count-subarrays-with-majority-element-i/)
  - [`topics/merge-sort/3737-count-subarrays-with-majority-element-i/`](../../merge-sort/3737-count-subarrays-with-majority-element-i/)
  - [`topics/counting/3737-count-subarrays-with-majority-element-i/`](../../counting/3737-count-subarrays-with-majority-element-i/)
  - [`topics/prefix-sum/3737-count-subarrays-with-majority-element-i/`](../../prefix-sum/3737-count-subarrays-with-majority-element-i/)

<p align="center">
  <img src="assets/lc3737_3d.svg" alt="3D visual solution for #3737 Count Subarrays With Majority Element I" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Count subarrays where `target` appears strictly more than half the time (same core as #3739 — optimized from `O(n^2)` down to `O(n)`!).

---

## Pseudocode

```text
FUNCTION countMajoritySubarrays(nums, target):
  Map target -> +1, others -> -1
  Maintain freq[pref] and running count `less` of prior prefixes < pref
  Update in O(1) per element because pref shifts by exactly ±1
```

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

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
