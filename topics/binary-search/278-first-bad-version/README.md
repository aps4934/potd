# 278. First Bad Version

<p align="center">
  <img src="https://img.shields.io/badge/Date-2027--01--01-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topics-Binary_Search_%7C_Interactive-8b5cf6?style=for-the-badge" alt="Binary Search and Interactive" />
</p>

<p align="center">
  <img src="assets/first_bad_version_hero_3d.jpg" alt="3D isometric illustration of LeetCode 278 showing good versions 1-3 in emerald green and bad versions 4-5 in coral red with binary search highlighting version 4" width="100%" />
</p>

- **LeetCode Link:** [278. First Bad Version](https://leetcode.com/problems/first-bad-version/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + 308 common & differential tests + `n = 2^31 - 1` stress tests)
- **Daily Folder:** [`daily_problems/2027-01-01/`](../../../daily_problems/2027-01-01/)
- **Topic Folder(s):**
  - [`topics/binary-search/278-first-bad-version/`](../../binary-search/278-first-bad-version/)
  - [`topics/interactive/278-first-bad-version/`](../../interactive/278-first-bad-version/)

---

## Problem Statement

You are a product manager and currently leading a team to develop a new product. Unfortunately, the latest version of your product fails the quality check. Since each version is developed based on the previous version, all the versions after a bad version are also bad.

Suppose you have `n` versions `[1, 2, ..., n]` and you want to find out the first bad one, which causes all the following ones to be bad.

You are given an API `bool isBadVersion(version)` which returns whether `version` is bad. Implement a function to find the first bad version. You should minimize the number of calls to the API.

> [!NOTE]
> Even when `n = 2^31 - 1 = 2,147,483,647`, `isBadVersion(v)` forms a **monotonic boolean predicate** `[False, ..., False, True, ..., True]`. Lower-bound binary search locates the exact transition point in at most **`31` API calls** (`O(log n)` time, `O(1)` space).

### Examples

| # | `n` | `bad` | API Call Trace | Output |
| :-: | :-: | :-: | :--- | :-: |
| 1 | `5` | `4` | `isBadVersion(3) -> false`, `isBadVersion(4) -> true` (or `3 -> F, 5 -> T, 4 -> T`) | `4` |
| 2 | `1` | `1` | `lo == hi == 1` (0 or 1 call depending on loop condition) | `1` |

**Constraints:** `1 <= bad <= n <= 2^31 - 1`.

---

## Key Intuition: Lower-Bound on a Monotonic Predicate

<p align="center">
  <img src="assets/first_bad_version_flow_3d.svg" alt="3D isometric diagram of monotonic version chain and binary search halving for LeetCode 278" width="100%" />
</p>

1. **Monotonic Suffix Property:** If version `b` is bad, then every version `v >= b` is also bad. Equivalently, if version `v` is good (`False`), then every version `<= v` is also good.
2. **Search Interval Invariant `[lo, hi]`:** Start with `lo = 1` and `hi = n`. Keep the first bad version inside `[lo, hi]` at every iteration while `lo < hi`.
3. **Asymmetric Updates:**
   - Compute overflow-safe midpoint `mid = lo + (hi - lo) // 2`.
   - If `isBadVersion(mid)` is `True`: `mid` itself might be the first bad version, so set **`hi = mid`** (never `mid - 1`!).
   - If `isBadVersion(mid)` is `False`: `mid` and all earlier versions are good, so set **`lo = mid + 1`**.

> [!IMPORTANT]
> Always use `while lo < hi:` with `hi = mid` and `lo = mid + 1`. Because `mid = lo + (hi - lo) // 2` rounds **down**, whenever `lo < hi` we always have `lo <= mid < hi`, guaranteeing the interval strictly shrinks on every step and never enters an infinite loop.

### Algorithm Flowchart

```mermaid
flowchart TD
    A["Initialize lo = 1, hi = n"] --> B{"Is lo < hi?"}
    B -- No --> C["Converged: lo == hi -> Return lo"]
    B -- Yes --> D["mid = lo + (hi - lo) // 2"]
    D --> E{"isBadVersion(mid)?"}
    E -- True --> F["mid is bad (keep candidate): hi = mid"]
    E -- False --> G["mid is good (discard left): lo = mid + 1"]
    F --> B
    G --> B
```

---

## 3 Approaches Compared

<p align="center">
  <img src="assets/approach_comparison_3d.svg" alt="3D isometric comparison of Brute Force O(n), Jump Search O(sqrt(n)), and Optimal Binary Search O(log n)" width="100%" />
</p>

### Approach 1 · Brute Force (Linear Version Scan)
- Query `isBadVersion(version)` sequentially for `version = 1, 2, ..., n`, returning the first version that evaluates to `True`.
- Uses **`O(1)`** space, but requires **`O(n)`** API calls (times out when `bad` approaches `2^31 - 1`).

```python
class Solution:
    def firstBadVersion(self, n: int) -> int:
        for version in range(1, n + 1):
            if isBadVersion(version):
                return version
        return n
```

### Approach 2 · Better (Jump / Block Search with Step `floor(sqrt(n))`)
- Partition `[1..n]` into blocks of size `step = max(1, int(n ** 0.5))`. Jump forward by `step` until `isBadVersion(curr)` is `True` (or `curr >= n`), then linearly scan the single candidate block `[max(1, curr - step + 1) .. min(n, curr)]`.
- Reduces API calls from `O(n)` to **`O(sqrt(n))`** (at most `~92,680` calls for `n = 2^31 - 1`) while keeping **`O(1)`** space.

```python
class Solution:
    def firstBadVersion(self, n: int) -> int:
        step = max(1, int(n ** 0.5))
        curr = step
        while curr < n and not isBadVersion(curr):
            curr += step
        start = max(1, curr - step + 1)
        end = min(n, curr)
        for version in range(start, end + 1):
            if isBadVersion(version):
                return version
        return n
```

### Approach 3 · Optimal (Overflow-Safe Lower-Bound Binary Search) ⭐ Optimal
- Maintain `[lo, hi]` with `lo = 1, hi = n`. While `lo < hi`, test `mid = lo + (hi - lo) // 2`: narrow right bound to `hi = mid` on `True`, or advance left bound to `lo = mid + 1` on `False`.
- Achieves optimal **`O(log n)`** API calls (`<= 31` for `n <= 2^31 - 1`) and **`O(1)`** space.

```python
class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo = 1
        hi = n
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
```

> [!TIP]
> Writing `mid = lo + (hi - lo) // 2` instead of `(lo + hi) // 2` is good practice across all languages: in fixed-width signed 32-bit integers (`C`, `C++`, `Java`), `lo + hi` overflows when `n = 2^31 - 1` and `lo > 0`.

---

## Visual Dry Run (`n = 5, bad = 4`)

```mermaid
flowchart LR
    S1["Step 1: [lo=1, hi=5], mid=3 -> F"] --> S2["Step 2: [lo=4, hi=5], mid=4 -> T"]
    S2 --> S3["Done: lo == hi == 4 -> Return 4"]
```

| Step | Range `[lo, hi]` | `mid = lo + (hi - lo) // 2` | `isBadVersion(mid)` | Update Rule | Next Range |
| :-: | :---: | :-: | :---: | :--- | :---: |
| `1` | `[1, 5]` | `3` | `False` | `lo = mid + 1 = 4` | `[4, 5]` |
| `2` | `[4, 5]` | `4` | `True` | `hi = mid = 4` | `[4, 4]` |
| `3` | `[4, 4]` | — | Loop exits (`lo == hi`) | Return `lo` | **`4`** |

---

<details>
<summary><b>Edge Cases &amp; Correctness Proof (click to expand)</b></summary>

1. **Minimum input (`n = 1, bad = 1`):** `lo = 1, hi = 1`; loop `lo < hi` does not execute and returns `1` immediately with `0` unnecessary API calls.
2. **First version is bad (`bad = 1`, e.g. `n = 2^31 - 1`):** `isBadVersion(mid)` is always `True`, so `hi` repeatedly halves down to `1` and `lo` stays `1`, converging at `lo == hi == 1`.
3. **Last version is bad (`bad = n`):** `isBadVersion(mid)` is `False` until `lo` reaches `n`, at which point `lo == hi == n` terminates and returns `n`.
4. **Loop Invariant & Termination Proof:**
   - **Invariant:** Prior to every iteration, the first bad version `b` satisfies `lo <= b <= hi`. Initially `1 <= b <= n`.
   - **Preservation:** Because `lo < hi` and `mid = lo + (hi - lo) // 2`, we have `lo <= mid < hi`.
     - If `isBadVersion(mid)` is `True`, then `b <= mid`, so `[lo, mid]` preserves `lo <= b <= hi` and strictly shrinks `hi - lo` (since `mid < hi`).
     - If `isBadVersion(mid)` is `False`, then `b > mid`, i.e. `b >= mid + 1`, so `[mid + 1, hi]` preserves `lo <= b <= hi` and strictly shrinks `hi - lo` (since `mid + 1 > lo`).
   - **Termination:** `hi - lo >= 0` strictly decreases every iteration, so the loop must terminate at `lo == hi`, where `lo <= b <= hi` implies `lo == b`.

</details>

---

## Complexity Summary

| Approach | Time (API Calls) | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Linear Version Scan | `O(n)` | `O(1)` | Brute Force | Sequential scan `1..n`; TLE at `n = 2^31 - 1` |
| 2. Jump / Block Search | `O(sqrt(n))` | `O(1)` | Block Skipping | Steps by `floor(sqrt(n))`, then scans 1 block |
| 3. **Lower-Bound Binary Search** ⭐ | **`O(log n)`** | **`O(1)`** | Binary Search | At most `31` calls for `n <= 2^31 - 1` |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 8 common tests (3 approaches), 300 differential tests (all 3), and 5 max-constraint tests (n=2147483647, max binary calls=31) passed!
```
