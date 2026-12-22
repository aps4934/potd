# 3545. Minimum Deletions for At Most K Distinct Characters

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--22-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-Hash_Table-8b5cf6?style=for-the-badge" alt="Hash Table" />
  <img src="https://img.shields.io/badge/Topic-String-0ea5e9?style=for-the-badge" alt="String" />
  <img src="https://img.shields.io/badge/Topic-Greedy-f59e0b?style=for-the-badge" alt="Greedy" />
  <img src="https://img.shields.io/badge/Topic-Sorting-ec4899?style=for-the-badge" alt="Sorting" />
  <img src="https://img.shields.io/badge/Topic-Counting-14b8a6?style=for-the-badge" alt="Counting" />
</p>

<p align="center">
  <img src="assets/min_deletions_3d.jpg" alt="3D isometric visualization of Minimum Deletions for At Most K Distinct Characters on s = aaabbc, k = 2" width="100%" />
</p>

- **LeetCode Link:** [3545. Minimum Deletions for At Most K Distinct Characters](https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + runnable test suite)
- **Daily Folder:** [`daily_problems/2026-12-22/`](../../../daily_problems/2026-12-22/)
- **Topic Folder(s):**
  - [`topics/hash-table/3545-minimum-deletions-for-at-most-k-distinct-characters/`](../../hash-table/3545-minimum-deletions-for-at-most-k-distinct-characters/)
  - [`topics/string/3545-minimum-deletions-for-at-most-k-distinct-characters/`](../../string/3545-minimum-deletions-for-at-most-k-distinct-characters/)
  - [`topics/greedy/3545-minimum-deletions-for-at-most-k-distinct-characters/`](../../greedy/3545-minimum-deletions-for-at-most-k-distinct-characters/)
  - [`topics/sorting/3545-minimum-deletions-for-at-most-k-distinct-characters/`](../../sorting/3545-minimum-deletions-for-at-most-k-distinct-characters/)
  - [`topics/counting/3545-minimum-deletions-for-at-most-k-distinct-characters/`](../../counting/3545-minimum-deletions-for-at-most-k-distinct-characters/)

---

## Problem Statement

You are given a string `s` consisting of lowercase English letters, and an integer `k`.

Your task is to delete some (possibly none) of the characters in the string so that the number of **distinct** characters in the resulting string is **at most** `k`.

Return the **minimum** number of deletions required to achieve this.

> [!NOTE]
> Deleting *partial* occurrences of a character leaves that character still present in the string, reducing nothing in distinct count. Therefore, to eliminate a character class from the distinct set, you must delete **all** of its occurrences!

### Examples

| # | `s` | `k` | Distinct `d` | Frequencies | Output | Explanation |
| :-: | :--- | :-: | :-: | :--- | :-: | :--- |
| 1 | `"abc"` | `2` | `3` | `[1, 1, 1]` | `1` | Remove `3 - 2 = 1` character class (cost `1`) |
| 2 | `"aabb"` | `2` | `2` | `[2, 2]` | `0` | Already `d <= k`, so `0` deletions needed |
| 3 | `"yyyzz"` | `1` | `2` | `[2, 3]` | `2` | Remove `'z'` (frequency `2`) to keep only `'y'` |

**Constraints:** `1 <= s.length <= 16` · `1 <= k <= 16` · `s` consists only of lowercase English letters `'a'–'z'`.

---

## Key Intuition: Delete the `d - k` Smallest Frequency Buckets

Suppose `s` contains `d` distinct characters.
- If `d <= k`, we already satisfy the condition — return `0`.
- Otherwise, we must choose `d - k` distinct characters to **completely erase**.
- Since erasing character `c` costs `freq[c]` deletions, picking the `d - k` characters with the **smallest frequencies** minimizes the total deletions.

<p align="center">
  <img src="assets/greedy_freq_3d.svg" alt="3D isometric SVG showing 26-letter counting and bucket-sorted greedy deletion of the d - k smallest frequencies" width="100%" />
</p>

> [!IMPORTANT]
> **Why partial deletions never help:** Deleting `freq[c] - 1` copies of `'c'` still leaves one `'c'` behind, contributing `+1` to the distinct count while wasting deletions. Every character class is either **kept intact** or **completely deleted**.

### Decision Flowchart

```mermaid
flowchart TD
    A["Input: string s, int k"] --> B["Count frequencies freq[26]\nand distinct count d"]
    B --> C{"d <= k?"}
    C -- Yes --> D["Return 0"]
    C -- No --> E["excess = d - k\nBucket counts into buckets[1..n]"]
    E --> F["Sweep f = 1 .. n"]
    F --> G{"buckets[f] > 0?"}
    G -- No --> F
    G -- Yes --> H["take = min(buckets[f], excess)\ndeletions += take * f\nexcess -= take"]
    H --> I{"excess == 0?"}
    I -- No --> F
    I -- Yes --> J["Return deletions"]
```

---

## 3 Approaches Compared

### Approach 1 · Brute Force (Subset Bitmask Enumeration)
- Collect the `d` distinct character frequencies into `freqs[0..d-1]`.
- Enumerate every subset `mask` in `[0, 2^d)` representing which distinct characters to **keep**.
- Among subsets with at most `k` set bits, track the maximum total kept frequency `best_keep`, and return `len(s) - best_keep`.
- **Limitation:** Exponential `O(2^d · d)` in the number of distinct characters `d` (fast only because `d <= 26` and here `n <= 16`).

```python
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs: List[int] = list(Counter(s).values())
        d = len(freqs)
        if d <= k:
            return 0

        total = len(s)
        best_keep = 0

        for mask in range(1 << d):
            kept_distinct = 0
            kept = 0
            for i in range(d):
                if (mask >> i) & 1:
                    kept_distinct += 1
                    if kept_distinct > k:
                        break
                    kept += freqs[i]
            if kept_distinct <= k and kept > best_keep:
                best_keep = kept

        return total - best_keep
```

### Approach 2 · Better (Hash Table + Greedy Sorting)
- Count frequencies using `collections.Counter(s)`.
- Sort the frequency values ascending and sum the first `d - k` entries (`sum(counts[:d - k])` if `d > k`, else `0`).
- **Win:** Concise 4-line interview solution in `O(n + d log d)` time.

```python
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())
        excess = len(counts) - k
        if excess <= 0:
            return 0
        return sum(counts[:excess])
```

### Approach 3 · Optimal (Fixed-26 Counting + Frequency Bucket Sweep) ⭐ Optimal
- Replace the hash table with a fixed 26-slot array `freq[26]`.
- Since every non-zero frequency is an integer in `[1, n]`, count how many distinct letters share each frequency in `buckets[1..n]`.
- Sweep `f = 1..n` and greedily consume `excess = d - k` character classes with **zero comparison sorting** in strictly `O(n + 26)` linear time!

```python
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        n = len(s)
        freq = [0] * 26
        distinct = 0
        for ch in s:
            idx = ord(ch) - 97
            if freq[idx] == 0:
                distinct += 1
            freq[idx] += 1

        excess = distinct - k
        if excess <= 0:
            return 0

        buckets = [0] * (n + 1)
        for f in freq:
            if f > 0:
                buckets[f] += 1

        deletions = 0
        for f in range(1, n + 1):
            cnt = buckets[f]
            if cnt == 0:
                continue
            take = cnt if cnt < excess else excess
            deletions += take * f
            excess -= take
            if excess == 0:
                break

        return deletions
```

> [!TIP]
> Because `Σ = 26` is constant for lowercase English letters, `buckets[1..n]` avoids `O(d log d)` sorting completely and scales linearly even if `s` has millions of characters!

---

## Visual Dry Run: `s = "aaabbc"`, `k = 2`

```mermaid
flowchart LR
    S["s = 'aaabbc'\nn = 6, k = 2"] --> F["freq: a=3, b=2, c=1\nd = 3, excess = 1"]
    F --> B["buckets:\nf=1 -> 1 ('c')\nf=2 -> 1 ('b')\nf=3 -> 1 ('a')"]
    B --> G["f=1: take = min(1, 1) = 1\ndeletions = 1 * 1 = 1\nexcess = 0"]
    G --> R["Return 1\n('aaabb' has 2 distinct)"]
```

| Step | Frequency `f` | `buckets[f]` | `excess` Before | `take = min(buckets[f], excess)` | `deletions` | `excess` After |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Init | — | — | `3 - 2 = 1` | — | `0` | `1` |
| 1 | `1` (`'c'`) | `1` | `1` | `1` | `0 + 1·1 = 1` | `0` ✅ |

---

<details>
<summary><b>Edge Cases &amp; Exchange-Argument Proof (click to expand)</b></summary>

1. **Already at most `k` distinct (`d <= k`):** Including `len(s) == 1` or `k >= 26`. Immediately returns `0`.
2. **All characters distinct (`"abcdef"`, `k = 1`):** Every frequency is `1`, so `buckets[1] = 6`, `take = min(6, 5) = 5`, returning `5`.
3. **All characters identical (`"aaaa"`, `k = 1`):** `d = 1 <= k`, returns `0`.
4. **Exchange Argument Proof:** Suppose an optimal kept set `S*` (of size `<= k`) omits some character `x` and includes some character `y` where `freq[x] > freq[y]`. Swapping `y` out for `x` keeps the number of distinct characters unchanged (`<= k`) while increasing kept characters by `freq[x] - freq[y] > 0` (strictly fewer deletions) — contradicting optimality of `S*`. Thus keeping the `k` largest frequencies (and deleting the `d - k` smallest) is **always** globally optimal.

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Bitmask Enumeration | `O(n + 2^d · d)` | `O(d)` | Brute Force | Explores all `2^d` kept subsets |
| 2. Hash Map + Sorting | `O(n + d log d)` | `O(d)` | Greedy + Sort | Cleanest 4-line Python code |
| 3. **26-Array + Bucket Sweep** ⭐ | `O(n + Σ)` | `O(n + Σ)` | Counting + Greedy | Strictly linear time (`Σ = 26`) |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 14 common tests (3 approaches) and 3 stress tests (2 fast approaches) passed!
```
