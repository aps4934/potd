# 1846. Maximum Element After Decreasing and Rearranging

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--28-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Maximum Element After Decreasing and Rearranging](https://leetcode.com/problems/maximum-element-after-decreasing-and-rearranging/)
- **Topics:** Array, Greedy, Sorting
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/1846-maximum-element-after-decreasing-and-rearranging/`](../../array/1846-maximum-element-after-decreasing-and-rearranging/)
  - [`topics/greedy/1846-maximum-element-after-decreasing-and-rearranging/`](../../greedy/1846-maximum-element-after-decreasing-and-rearranging/)
  - [`topics/sorting/1846-maximum-element-after-decreasing-and-rearranging/`](../../sorting/1846-maximum-element-after-decreasing-and-rearranging/)

<p align="center">
  <img src="assets/lc1846_3d.svg" alt="3D visual solution for #1846 Maximum Element After Decreasing and Rearranging" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Rearrange and only decrease elements so `arr[0] == 1` and `|arr[i] - arr[i-1]| <= 1`, maximizing `max(arr)`. Optimal counting sort achieves **`O(n)`**!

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

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
