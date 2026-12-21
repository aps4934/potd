# 2060. Check if an Original String Exists Given Two Encoded Strings

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--21-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-String-8b5cf6?style=for-the-badge" alt="String" />
  <img src="https://img.shields.io/badge/Topic-Dynamic_Programming-f59e0b?style=for-the-badge" alt="Dynamic Programming" />
</p>

<p align="center">
  <img src="assets/encoded_strings_3d.jpg" alt="3D visualization showing s1 'l123e' and s2 '44' matching the original string 'leetcode'" width="100%" />
</p>

- **LeetCode Link:** [Check if an Original String Exists Given Two Encoded Strings](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + runnable test suite)
- **Daily Folder:** [`daily_problems/2026-12-21/`](../../../daily_problems/2026-12-21/)
- **Topic Folder(s):**
  - [`topics/string/2060-check-if-an-original-string-exists-given-two-encoded-strings/`](../../string/2060-check-if-an-original-string-exists-given-two-encoded-strings/)
  - [`topics/dynamic-programming/2060-check-if-an-original-string-exists-given-two-encoded-strings/`](../../dynamic-programming/2060-check-if-an-original-string-exists-given-two-encoded-strings/)

---

## Problem Statement

An original string of lowercase English letters can be encoded by:
1. Arbitrarily **splitting** it into a sequence of non-empty substrings.
2. Arbitrarily choosing some elements and replacing each with **its length** (as a numeric string).
3. **Concatenating** the sequence into the encoded string.

Given two encoded strings `s1` and `s2` containing lowercase English letters and digits `'1'–'9'`, return `true` if **at least one** original string could be encoded as both `s1` and `s2`. Otherwise return `false`.

> [!NOTE]
> The number of consecutive digits in `s1` and `s2` **never exceeds `3`**, and `'0'` never appears.

### Examples

| # | `s1` | `s2` | Output | Visual Explanation |
| :-: | :--- | :--- | :-: | :--- |
| 1 | `"internationalization"` | `"i18n"` | `true` | `"i"` + `18 chars` + `"n"` matches `"internationalization"` |
| 2 | `"l123e"` | `"44"` | `true` | `"leetcode"` → `["l","1","2","3","e"]` and `["4","4"]` *(shown in 3D above)* |
| 3 | `"a5b"` | `"c5b"` | `false` | First letter must be both `'a'` and `'c'` — impossible |

**Constraints:** `1 <= s1.length, s2.length <= 40` · letters `'a'–'z'` and digits `'1'–'9'` · max 3 consecutive digits.

---

## Key Intuition: Track the `diff` Balance

The tricky part is that **consecutive digits can be grouped in multiple ways**:

| Digit Run | Possible Splits | Possible Wildcard Lengths |
| :---: | :--- | :--- |
| `"1"` | `1` | `{1}` |
| `"12"` | `1+2`, `12` | `{3, 12}` |
| `"123"` | `1+2+3`, `12+3`, `1+23`, `123` | `{6, 15, 24, 123}` |

Instead of building actual candidate strings (astronomically large!), we only need **three numbers**:
- `i` — current index in `s1`
- `j` — current index in `s2`
- `diff` — **signed wildcard offset** (unmatched characters owed):

$$\text{diff} = (\text{expanded length consumed from } s_1) - (\text{expanded length consumed from } s_2)$$

<p align="center">
  <img src="assets/diff_balance_3d.jpg" alt="3D balance rail showing diff in [-999, +999]: diff < 0 advances s1, diff = 0 matches letters, diff > 0 advances s2" width="100%" />
</p>

> [!IMPORTANT]
> **Why `|diff| <= 999` is always guaranteed:** Because we **always advance the lagging side** (`diff < 0` advances `s1`, `diff > 0` advances `s2`), adding at most `+999` from `diff <= 0` keeps `diff <= 999`, and subtracting at most `999` from `diff >= 0` keeps `diff >= -999`.

### Decision Rules (State Transition Flowchart)

```mermaid
flowchart TD
    S["State: (i, j, diff)"] --> End{"i == n AND j == m?"}
    End -- Yes --> Win["Return (diff == 0)"]
    End -- No --> Sign{"Compare diff with 0"}

    Sign -- "diff == 0" --> BothAlpha{"Both s1[i] & s2[j]\nare letters?"}
    BothAlpha -- Yes --> Match["Must satisfy s1[i] == s2[j]\n-> (i+1, j+1, 0)"]
    BothAlpha -- No --> DigitZero["Expand 1..3 digits on\ns1 -> (k, j, +val)\nor s2 -> (i, k, -val)"]

    Sign -- "diff < 0 (s1 behind)" --> S1Type{"s1[i] type?"}
    S1Type -- Letter --> S1A["(i+1, j, diff + 1)"]
    S1Type -- Digit --> S1D["For 1..3 digits:\n(k, j, diff + val)"]

    Sign -- "diff > 0 (s2 behind)" --> S2Type{"s2[j] type?"}
    S2Type -- Letter --> S2A["(i, j+1, diff - 1)"]
    S2Type -- Digit --> S2D["For 1..3 digits:\n(i, k, diff - val)"]
```

---

## 3 Approaches Compared

### Approach 1 · Brute Force DFS (Tokenized Streams, No Memoization)
- Splits each string into alternating tokens: single letters (`str`) and digit runs pre-expanded into tuples of sums (e.g., `"123"` → `(6, 15, 24, 123)`).
- Explores recursively without caching.
- **Limitation:** Overlapping `(i, j, diff)` states cause exponential recomputation on long strings.

### Approach 2 · Top-Down DP (Memoized DFS on `(i, j, diff)`)
- Works directly on raw indices `(i, j, diff)` with `@lru_cache(None)`.
- Taking 1, 2, or 3 consecutive digits per recursive call automatically generates **every** valid digit split without pre-tokenizing!
- **Win:** Every `(i, j, diff)` state is computed at most once.

### Approach 3 · Bottom-Up Iterative DP (Reachable `diff` Sets) ⭐ Optimal

<p align="center">
  <img src="assets/dp_grid_3d.svg" alt="3D isometric 5x5 DP table showing topological flow from (0,0) {0} to (n,m) 0" width="100%" />
</p>

- Every transition **strictly increases `i + j`** (`+1`, `+2`, or `+3`).
- Therefore, simple nested loops `for i in range(n + 1): for j in range(m + 1):` visit every state in a **guaranteed valid topological (DAG) order**!
- `dp[i][j]` holds only the **actually reachable** `diff` values — skipping unreachable states and avoiding recursion overhead.
- Final answer: `0 in dp[n][m]`.

> [!TIP]
> Precomputing `digit_prefixes(s, start)` avoids repeatedly slicing strings and calling `int()` inside the inner DP loop.

---

## Visual Dry Run: `s1 = "l123e"`, `s2 = "44"`

```mermaid
flowchart LR
    A["(0,0, 0)\nStart"] -- "s2: 4" --> B["(0,1, -4)"]
    B -- "s1: 'l'" --> C["(1,1, -3)"]
    C -- "s1: 1" --> D["(2,1, -2)"]
    D -- "s1: 2" --> E["(3,1, 0)"]
    E -- "s1: 3" --> F["(4,1, +3)"]
    F -- "s2: 4" --> G["(4,2, -1)"]
    G -- "s1: 'e'" --> H["(5,2, 0)\nMATCH ✓"]
```

| Step | State `(i, j, diff)` | Remaining `s1[i:]` | Remaining `s2[j:]` | Action | Next State |
| :-: | :-: | :--- | :--- | :--- | :-: |
| 1 | `(0, 0, 0)` | `"l123e"` | `"44"` | `diff == 0`, expand `s2[0]` (`4`) | `(0, 1, -4)` |
| 2 | `(0, 1, -4)` | `"l123e"` | `"4"` | `diff < 0`, consume `'l'` from `s1` | `(1, 1, -3)` |
| 3 | `(1, 1, -3)` | `"123e"` | `"4"` | `diff < 0`, take digit `1` from `s1` | `(2, 1, -2)` |
| 4 | `(2, 1, -2)` | `"23e"` | `"4"` | `diff < 0`, take digit `2` from `s1` | `(3, 1, 0)` |
| 5 | `(3, 1, 0)` | `"3e"` | `"4"` | `diff == 0`, take digit `3` from `s1` | `(4, 1, +3)` |
| 6 | `(4, 1, +3)` | `"e"` | `"4"` | `diff > 0`, take digit `4` from `s2` | `(4, 2, -1)` |
| 7 | `(4, 2, -1)` | `"e"` | `""` | `diff < 0`, consume `'e'` from `s1` | **`(5, 2, 0)` ✅** |

---

<details>
<summary><b>Edge Cases & Correctness Proof (click to expand)</b></summary>

1. **No `'0'` in input:** Every remaining character adds `>= 1` length, so if one string ends while `diff == 0` and the other hasn't, it's immediately `False`.
2. **Both pointers on digits when `diff == 0`:** We only expand `s1` (not both simultaneously). Because `diff` becomes positive, the very next step is forced to expand `s2` — zero duplicate branches.
3. **Multiple splits of the same digits:** e.g., `"123"` matches `"6"`, `"15"`, `"24"`, and `"123"`.
4. **Max 3-digit runs:** `"a999b999c"` stays strictly inside `|diff| <= 999`.
5. **Leading/trailing digits vs letters:** Handled symmetrically by the sign of `diff`.

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Best Use |
| :--- | :---: | :---: | :--- | :--- |
| 1. Brute Force DFS | Exponential | `O(n + m)` | Backtracking | Learning base intuition |
| 2. Top-Down Memo DP | `O(n · m · D)` | `O(n · m · D)` | Memoization | Cleanest interview code |
| 3. **Bottom-Up Iterative DP** ⭐ | `O(n · m · D)` | `O(n · m · D)` | Tabulation (DAG) | Fastest, zero recursion |

> Where `D <= 1999` is the bounded offset range `[-999, +999]` (in practice, much fewer reachable values per `(i, j)`).

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 15 common tests (3 approaches) and 7 stress tests (2 DP approaches) passed!
```
