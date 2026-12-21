# 3739. Count Subarrays With Majority Element II

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--07--02-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Count Subarrays With Majority Element II](https://leetcode.com/problems/count-subarrays-with-majority-element-ii/)
- **Topics:** Array, Hash Table, Divide and Conquer, Segment Tree, Merge Sort, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/3739-count-subarrays-with-majority-element-ii/`](../../array/3739-count-subarrays-with-majority-element-ii/)
  - [`topics/hash-table/3739-count-subarrays-with-majority-element-ii/`](../../hash-table/3739-count-subarrays-with-majority-element-ii/)
  - [`topics/divide-and-conquer/3739-count-subarrays-with-majority-element-ii/`](../../divide-and-conquer/3739-count-subarrays-with-majority-element-ii/)
  - [`topics/segment-tree/3739-count-subarrays-with-majority-element-ii/`](../../segment-tree/3739-count-subarrays-with-majority-element-ii/)
  - [`topics/merge-sort/3739-count-subarrays-with-majority-element-ii/`](../../merge-sort/3739-count-subarrays-with-majority-element-ii/)
  - [`topics/prefix-sum/3739-count-subarrays-with-majority-element-ii/`](../../prefix-sum/3739-count-subarrays-with-majority-element-ii/)

<p align="center">
  <img src="assets/lc3739_3d.svg" alt="3D visual solution for #3739 Count Subarrays With Majority Element II" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Transform `nums[i]` to `+1` if equal to `target` else `-1`. A subarray `[l..r]` is valid iff `pref[l] < pref[r+1]` — solved in **O(n)** by tracking `less_than` as `pref` shifts by `±1`!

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

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
