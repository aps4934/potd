# 1840. Maximum Building Height

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--20-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Maximum Building Height](https://leetcode.com/problems/maximum-building-height/)
- **Topics:** Array, Math, Sorting
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/1840-maximum-building-height/`](../../array/1840-maximum-building-height/)
  - [`topics/math/1840-maximum-building-height/`](../../math/1840-maximum-building-height/)
  - [`topics/sorting/1840-maximum-building-height/`](../../sorting/1840-maximum-building-height/)

<p align="center">
  <img src="assets/lc1840_3d.svg" alt="3D visual solution for #1840 Maximum Building Height" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Propagate slope-1 height constraints left-to-right and right-to-left across sorted restrictions, then compute the peak between each adjacent pair: `max(h1, h2) + (gap - |h1 - h2|) // 2`.

---

## Pseudocode

```text
FUNCTION maxBuilding(n, restrictions):
  Add [1, 0] and (if missing) [n, n - 1]
  SORT restrictions BY id ASC
  Forward pass:  h[i] = MIN(h[i], h[i-1] + (id[i] - id[i-1]))
  Backward pass: h[i] = MIN(h[i], h[i+1] + (id[i+1] - id[i]))
  ans = 0
  FOR each adjacent pair (i-1, i):
    peak = (h[i-1] + h[i] + id[i] - id[i-1]) DIV 2
    ans = MAX(ans, peak)
  RETURN ans
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Two-pass + abs formula | `O(r log r)` | `O(r)` |
| 2. Separate arrays | `O(r log r)` | `O(r)` |
| 3. Compact midpoint sweep | `O(r log r)` | `O(r)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
