# 2053. Kth Distinct String in an Array

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--30-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-Array-8b5cf6?style=for-the-badge" alt="Array" />
  <img src="https://img.shields.io/badge/Topic-Hash_Table-0ea5e9?style=for-the-badge" alt="Hash Table" />
  <img src="https://img.shields.io/badge/Topic-String-f59e0b?style=for-the-badge" alt="String" />
  <img src="https://img.shields.io/badge/Topic-Counting-ec4899?style=for-the-badge" alt="Counting" />
</p>

<p align="center">
  <img src="assets/kth_distinct_hero_3d.jpg" alt="3D isometric illustration of LeetCode 2053 showing array tiles flowing into a frequency hash map and selecting k=2 distinct string 'a'" width="100%" />
</p>

- **LeetCode Link:** [2053. Kth Distinct String in an Array](https://leetcode.com/problems/kth-distinct-string-in-an-array/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + 350 differential & edge-case tests + `n = 1000` stress test)
- **Daily Folder:** [`daily_problems/2026-12-30/`](../../../daily_problems/2026-12-30/)
- **Topic Folder(s):**
  - [`topics/array/2053-kth-distinct-string-in-an-array/`](../../array/2053-kth-distinct-string-in-an-array/)
  - [`topics/hash-table/2053-kth-distinct-string-in-an-array/`](../../hash-table/2053-kth-distinct-string-in-an-array/)
  - [`topics/string/2053-kth-distinct-string-in-an-array/`](../../string/2053-kth-distinct-string-in-an-array/)
  - [`topics/counting/2053-kth-distinct-string-in-an-array/`](../../counting/2053-kth-distinct-string-in-an-array/)

---

## Problem Statement

A **distinct string** is a string that is present **only once** in an array.

Given an array of strings `arr` and an integer `k`, return *the `k`-th **distinct string** present in `arr`*. If there are **fewer** than `k` distinct strings, return an **empty string** `""`.

Note that strings are considered in the **order in which they appear** in `arr`.

> [!NOTE]
> Even though `arr.length <= 1000` permits an `O(n^2)` pairwise scan to pass, **two-pass hash counting** solves the problem in linear `O(n * L)` time (`L <= 5` is the string length) while naturally preserving the original appearance order.

### Examples

| # | `arr` | `k` | Distinct Strings (in order) | Output |
| :-: | :--- | :-: | :--- | :-: |
| 1 | `["d", "b", "c", "b", "c", "a"]` | `2` | `["d", "a"]` | `"a"` |
| 2 | `["aaa", "aa", "a"]` | `1` | `["aaa", "aa", "a"]` | `"aaa"` |
| 3 | `["a", "b", "a"]` | `3` | `["b"]` (fewer than `3`) | `""` |

**Constraints:** `1 <= k <= arr.length <= 1000`, `1 <= arr[i].length <= 5`, `arr[i]` consists of lowercase English letters.

---

## Key Intuition: Frequency Counting + Order-Preserving Scan

<p align="center">
  <img src="assets/kth_distinct_flow_3d.svg" alt="3D isometric diagram of Pass 1 frequency counting and Pass 2 order-preserving scan for LeetCode 2053" width="100%" />
</p>

1. **Uniqueness is a global property:** You cannot tell at index `i` whether `arr[i]` is distinct without knowing whether it appears again later in `arr`. That rules out a naive single-pass greedy return.
2. **Two clean passes solve order preservation for free:**
   - **Pass 1:** Count occurrences of every string in `freq[s]`.
   - **Pass 2:** Walk `arr` from left to right. Every string with `freq[s] == 1` is guaranteed to be distinct and appears in exact original array order. Decrement `k` on each hit and return immediately when `k == 0`.
3. **Graceful fallback:** If Pass 2 finishes with `k > 0`, fewer than `k` distinct strings existed, so return `""`.

> [!IMPORTANT]
> Do **not** skip strings by inserting into a `set` only—a `set` tells you whether a string was seen, not whether it appeared **once** versus **two or more times**. Either track exact counts (`freq[s] == 1`) or maintain two sets (`seen` and `duplicates`).

### Algorithm Flowchart

```mermaid
flowchart TD
    A["Pass 1: Build freq[s] = count of s in arr"] --> B["Initialize rem = k, i = 0"]
    B --> C{"i < len(arr)?"}
    C -- No --> D["Return empty string ''"]
    C -- Yes --> E{"freq[arr[i]] == 1?"}
    E -- No --> F["i += 1 (skip duplicate)"]
    E -- Yes --> G["rem -= 1"]
    G --> H{"rem == 0?"}
    H -- Yes --> I["Return arr[i]"]
    H -- No --> F
    F --> C
```

---

## 3 Approaches Compared

<p align="center">
  <img src="assets/approach_comparison_3d.svg" alt="3D isometric comparison of Brute Force, Indexed Sort, and Two-Pass Hash Map approaches" width="100%" />
</p>

### Approach 1 · Brute Force (Nested Pairwise Uniqueness Scan)
- For each index `i`, scan every index `j` (`0 <= j < n`) to verify no other element equals `arr[i]`.
- Uses **`O(1)` auxiliary space**, at the cost of `O(n^2 * L)` time.

```python
class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        n = len(arr)
        rem = k
        for i in range(n):
            is_distinct = True
            for j in range(n):
                if i != j and arr[i] == arr[j]:
                    is_distinct = False
                    break
            if is_distinct:
                rem -= 1
                if rem == 0:
                    return arr[i]
        return ""
```

### Approach 2 · Better (Sorting Indexed Pairs to Group Duplicates)
- Sort `(arr[i], i)` pairs lexicographically so equal strings become adjacent. Mark `is_distinct[orig_i] = True` iff an entry differs from both neighbors in the sorted array, then scan `0 .. n - 1` in original order.
- Drops time from `O(n^2 * L)` to **`O(n log n * L)`** without needing a hash table.

```python
class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        n = len(arr)
        indexed = sorted((s, i) for i, s in enumerate(arr))
        is_distinct = [False] * n

        for idx, (s, orig_i) in enumerate(indexed):
            diff_prev = idx == 0 or indexed[idx - 1][0] != s
            diff_next = idx == n - 1 or indexed[idx + 1][0] != s
            if diff_prev and diff_next:
                is_distinct[orig_i] = True

        rem = k
        for i, flag in enumerate(is_distinct):
            if flag:
                rem -= 1
                if rem == 0:
                    return arr[i]
        return ""
```

### Approach 3 · Optimal (Two-Pass Hash Map Frequency Counting) ⭐ Optimal
- Build `freq = Counter(arr)` in Pass 1, then iterate `arr` in original order in Pass 2 and return the `k`-th string whose frequency is `1`.
- Achieves optimal **`O(n * L)`** average time and **`O(n * L)`** space.

```python
class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        freq = Counter(arr)
        rem = k
        for s in arr:
            if freq[s] == 1:
                rem -= 1
                if rem == 0:
                    return s
        return ""
```

> [!TIP]
> Since Python 3.7+, `dict` (and `Counter`) preserves insertion order! That means in Python you could even walk `for s, cnt in freq.items():` in Pass 2 instead of re-scanning `arr` — iterating over fewer keys when duplicates are common, while keeping the exact same `O(n * L)` asymptotic bound. Scanning `arr` directly keeps the logic universal across C, C++, Java, and Python.

---

## Visual Dry Run (`arr = ["d", "b", "c", "b", "c", "a"], k = 2`)

```mermaid
flowchart LR
    P1["Pass 1: freq = {'d':1, 'b':2, 'c':2, 'a':1}"] --> S0["i=0 'd': freq=1 -> rem=1"]
    S0 --> S1["i=1 'b': freq=2 -> skip"]
    S1 --> S2["i=2 'c': freq=2 -> skip"]
    S2 --> S3["i=3 'b': freq=2 -> skip"]
    S3 --> S4["i=4 'c': freq=2 -> skip"]
    S4 --> S5["i=5 'a': freq=1 -> rem=0 -> Return 'a'"]
```

| Step (`i`) | `s = arr[i]` | `freq[s]` | Action | `rem` after step | Output? |
| :---: | :---: | :-: | :--- | :-: | :-: |
| `0` | `"d"` | `1` | Distinct (`1st`) → decrement `rem` | `1` | — |
| `1` | `"b"` | `2` | Duplicate → skip | `1` | — |
| `2` | `"c"` | `2` | Duplicate → skip | `1` | — |
| `3` | `"b"` | `2` | Duplicate → skip | `1` | — |
| `4` | `"c"` | `2` | Duplicate → skip | `1` | — |
| `5` | `"a"` | `1` | Distinct (`2nd`) → `rem` reaches `0` | `0` | **`"a"`** |

---

<details>
<summary><b>Edge Cases &amp; Correctness Proof (click to expand)</b></summary>

1. **Single element (`arr = ["only"], k = 1`):** `freq["only"] = 1`, `rem` becomes `0` at `i = 0`, returns `"only"`.
2. **All duplicates (`arr = ["dup", "dup"], k = 1`):** `freq["dup"] = 2`, Pass 2 never decrements `rem`, returns `""`.
3. **Duplicates interleaved before distinct strings (`arr = ["a", "b", "a", "c", "b", "d"], k = 1`):** `"a"` and `"b"` both have `freq == 2`, so `"c"` is the 1st distinct string (`k = 1 -> "c"`), and `"d"` is the 2nd (`k = 2 -> "d"`).
4. **Why Two-Pass Hash Counting is exact:** Because `freq[s]` equals the exact multiplicity of `s` across the entire array `arr`, `freq[s] == 1` holds if and only if `s` is distinct. Scanning `arr[0 .. n - 1]` visits every distinct string once in strictly increasing index order, so the `k`-th visit where `freq[arr[i]] == 1` is uniquely the `k`-th distinct string (or `""` if fewer than `k` exist).

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Nested Pairwise Scan | `O(n^2 * L)` | `O(1)` | Brute Force | Zero extra memory; checks `i != j` |
| 2. Sort Indexed Pairs | `O(n log n * L)` | `O(n)` | Sorting + Boolean Mask | Deterministic without hashing |
| 3. **Two-Pass Hash Map** ⭐ | **`O(n * L)` avg** | **`O(n * L)`** | Hash Table + Counting | Optimal single frequency pass + order scan |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 10 common tests (3 approaches), 340 differential tests (all 3), and n=1000 stress test (result='s499') passed!
```
