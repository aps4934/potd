# 2262. Total Appeal of A String

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--23-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-Hash_Table-8b5cf6?style=for-the-badge" alt="Hash Table" />
  <img src="https://img.shields.io/badge/Topic-String-0ea5e9?style=for-the-badge" alt="String" />
  <img src="https://img.shields.io/badge/Topic-Dynamic_Programming-ec4899?style=for-the-badge" alt="Dynamic Programming" />
</p>

<p align="center">
  <img src="assets/appeal_dp_3d.svg" alt="3D isometric visualization of Rolling DP and Last-Seen Jump for Total Appeal of A String on s = abbca" width="100%" />
</p>

- **LeetCode Link:** [2262. Total Appeal of A String](https://leetcode.com/problems/total-appeal-of-a-string/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + runnable test suite)
- **Daily Folder:** [`daily_problems/2026-12-23/`](../../../daily_problems/2026-12-23/)
- **Topic Folder(s):**
  - [`topics/hash-table/2262-total-appeal-of-a-string/`](../../hash-table/2262-total-appeal-of-a-string/)
  - [`topics/string/2262-total-appeal-of-a-string/`](../../string/2262-total-appeal-of-a-string/)
  - [`topics/dynamic-programming/2262-total-appeal-of-a-string/`](../../dynamic-programming/2262-total-appeal-of-a-string/)

---

## Problem Statement

The **appeal** of a string is the number of **distinct** characters found in the string.

- For example, the appeal of `"abbca"` is `3` because it has `3` distinct characters: `'a'`, `'b'`, and `'c'`.

Given a string `s`, return the **total appeal of all of its substrings**. A **substring** is a contiguous sequence of characters within a string.

> [!NOTE]
> A string of length `n` has `n * (n + 1) / 2` non-empty substrings (up to `~5 × 10^9` when `n = 10^5`). Explicitly scanning every substring in `O(n^2)` times out, so we must aggregate character contributions in `O(n)`.

### Examples

| # | `s` | Substring Counts by Length | Total Appeal | Explanation |
| :-: | :--- | :--- | :-: | :--- |
| 1 | `"abbca"` | `5 + 7 + 7 + 6 + 3` | `28` | Repeated `'b'` and `'a'` do not add duplicate appeal when they overlap |
| 2 | `"code"` | `4 + 6 + 6 + 4` | `20` | All 4 letters are distinct, so every length-`L` substring has appeal `L` |

**Constraints:** `1 <= s.length <= 10^5` · `s` consists of lowercase English letters `'a'–'z'`.

---

## Key Intuition: How Much Does `s[i]` Add When Extending Substrings to Index `i`?

Let `dp[i]` be the **sum of appeals of all substrings ending at index `i`**.

When we append `s[i]` to every substring ending at `i - 1` (plus start the new length-1 substring `s[i..i]`):
- Suppose `prev = last_seen[s[i]]` is the most recent index before `i` where `s[i]` appeared (`-1` if never seen yet).
- For any start index `l` with `0 <= l <= prev`, `s[l..i-1]` **already contains** `s[i]`, so appending `s[i]` adds **`0`** to its appeal.
- For any start index `l` with `prev + 1 <= l <= i`, `s[l..i-1]` **does not contain** `s[i]`, so `s[i]` is brand new and adds **`+1`** to its appeal!
- There are exactly **`i - prev`** such starting indices (`prev + 1` through `i` inclusive).

Therefore:

```text
curr_dp = curr_dp + (i - last_seen[s[i]])
total  += curr_dp
last_seen[s[i]] = i
```

<p align="center">
  <img src="assets/complementary_gaps_3d.svg" alt="3D isometric diagram showing Complementary Gap Counting per character on s = abbca" width="100%" />
</p>

> [!IMPORTANT]
> **Why `last_seen[c]` suffices:** Even if character `c` appeared 10 times earlier, every substring starting at or before its **most recent** previous index already includes `c` via that previous occurrence. Only substrings starting strictly *after* `last_seen[c]` gain `+1`!

### Decision Flowchart

```mermaid
flowchart TD
    A["Initialize last_seen[26] = -1\ncurr_dp = 0, total = 0"] --> B["For i, ch in enumerate(s)"]
    B --> C["code = ord(ch) - 97\nprev = last_seen[code]"]
    C --> D["New starts gaining ch:\ndelta = i - prev"]
    D --> E["curr_dp += delta\ntotal += curr_dp"]
    E --> F["last_seen[code] = i"]
    F --> G{"More characters?"}
    G -- Yes --> B
    G -- No --> H["Return total"]
```

---

## 3 Approaches Compared

### Approach 1 · Brute Force (Substring Enumeration + 26-Bit Mask)
- Fix every left endpoint `i` from `0` to `n - 1` and expand `j` rightward to `n - 1`.
- Track distinct letters inside `s[i..j]` using a single 26-bit integer `seen_mask`.
- **Limitation:** `O(n^2)` time — exceeds time limits when `n = 10^5`.

```python
class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        total = 0
        for i in range(n):
            seen_mask = 0
            distinct = 0
            for j in range(i, n):
                bit = 1 << (ord(s[j]) - 97)
                if not (seen_mask & bit):
                    seen_mask |= bit
                    distinct += 1
                total += distinct
        return total
```

### Approach 2 · Better (Hash Table + Complementary Gap Counting)
- Group all occurrence indices of each present character `ch` in a hash table `positions[ch]`.
- Out of all `n * (n + 1) // 2` substrings, a character `ch` is **absent** only from substrings lying completely inside the gaps between consecutive occurrences of `ch`.
- Subtract `gap * (gap + 1) // 2` for every gap from `total_substrings` to get `ch`'s exact total contribution across all substrings in `O(n)` time.

```python
class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        positions: Dict[str, List[int]] = defaultdict(list)
        for idx, ch in enumerate(s):
            positions[ch].append(idx)

        total_substrings = n * (n + 1) // 2
        total_appeal = 0

        for idxs in positions.values():
            without_char = 0
            prev = -1
            for pos in idxs:
                gap = pos - prev - 1
                without_char += gap * (gap + 1) // 2
                prev = pos
            tail_gap = n - prev - 1
            without_char += tail_gap * (tail_gap + 1) // 2
            total_appeal += total_substrings - without_char

        return total_appeal
```

### Approach 3 · Optimal (1D Rolling DP + Fixed-26 Last-Seen Array) ⭐ Optimal
- Maintain `curr_dp` (total appeal of substrings ending at `i`) and `last_seen[26]` initialized to `-1`.
- At index `i`, only starting indices in `[last_seen[code] + 1, i]` gain `+1`, so `curr_dp += i - last_seen[code]`.
- Accumulate `curr_dp` into `total` and update `last_seen[code] = i` in a single `O(n)` pass with `O(1)` auxiliary space.

```python
class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = [-1] * 26
        curr_dp = 0
        total = 0

        for i, ch in enumerate(s):
            code = ord(ch) - 97
            curr_dp += i - last_seen[code]
            total += curr_dp
            last_seen[code] = i

        return total
```

> [!TIP]
> In strongly typed languages like C/C++, `total` can reach `~1.3 × 10^11` when `n = 10^5`, which overflows a 32-bit `int` — always accumulate in a 64-bit integer (`long long` in C11).

---

## Visual Dry Run: `s = "abbca"`

```mermaid
flowchart LR
    S0["i=0 'a'\nprev=-1 -> +1\ndp=1, total=1"] --> S1["i=1 'b'\nprev=-1 -> +2\ndp=3, total=4"]
    S1 --> S2["i=2 'b'\nprev=1 -> +1\ndp=4, total=8"]
    S2 --> S3["i=3 'c'\nprev=-1 -> +4\ndp=8, total=16"]
    S3 --> S4["i=4 'a'\nprev=0 -> +4\ndp=12, total=28"]
```

| Index `i` | `s[i]` | `prev = last_seen[s[i]]` | New Starts `i - prev` | Substrings Ending at `i` | `curr_dp` | Running `total` |
| :-: | :-: | :-: | :-: | :--- | :-: | :-: |
| `0` | `'a'` | `-1` | `0 - (-1) = 1` | `"a"` (`1`) | `1` | `1` |
| `1` | `'b'` | `-1` | `1 - (-1) = 2` | `"ab"` (`2`), `"b"` (`1`) | `3` | `4` |
| `2` | `'b'` | `1` | `2 - 1 = 1` | `"abb"` (`2`), `"bb"` (`1`), `"b"` (`1`) | `4` | `8` |
| `3` | `'c'` | `-1` | `3 - (-1) = 4` | `"abbc"` (`3`), `"bbc"` (`2`), `"bc"` (`2`), `"c"` (`1`) | `8` | `16` |
| `4` | `'a'` | `0` | `4 - 0 = 4` | `"abbca"` (`3`), `"bbca"` (`3`), `"bca"` (`3`), `"ca"` (`2`), `"a"` (`1`) | `12` | `28` ✅ |

---

<details>
<summary><b>Edge Cases &amp; Algebraic Equivalence Proof (click to expand)</b></summary>

1. **Single character (`"a"`):** `i = 0`, `prev = -1`, `curr_dp = 1`, returns `1`.
2. **All identical characters (`"aaaa"`):** For `i > 0`, `prev = i - 1`, so `i - prev = 1` every step. `curr_dp` increments by `1` each time (`1, 2, 3, 4`), summing to `n * (n + 1) / 2 = 10`.
3. **All distinct characters (`"code"`):** `prev = -1` at every index, so `curr_dp[i] = (i + 1)(i + 2) / 2` (`1, 3, 6, 10`), summing to `20`.
4. **Equivalence between DP and Per-Occurrence Contribution:**
   If `s[i]` is credited only for substrings where `i` is the *rightmost* occurrence of `s[i]`, or equivalently *leftmost*:
   Summing `i - last_seen[s[i]]` across `curr_dp[i]` means index `i`'s delta `i - last_seen[s[i]]` stays inside `curr_dp` for every subsequent `j >= i` (`n - i` times!).
   Thus:
   `sum_{i=0}^{n-1} curr_dp[i] = sum_{i=0}^{n-1} (i - last_seen[s[i]]) * (n - i)`,
   which is the exact count of pairs `(l, r)` with `last_seen[s[i]] < l <= i <= r < n`!

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Substring + 26-Bit Mask | `O(n^2)` | `O(1)` | Brute Force | Enumerates all `n(n+1)/2` substrings |
| 2. Hash Map + Gap Complement | `O(n)` | `O(n)` | Hash Table + Counting | Stores occurrence lists per distinct letter |
| 3. **Rolling DP + `last_seen[26]`** ⭐ | `O(n)` | `O(1)` | Dynamic Programming | Single pass, `26`-element stack array |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 13 common tests (3 approaches), 3 stress tests, and 3 differential tests passed!
```
