# 2060. Check if an Original String Exists Given Two Encoded Strings

- **Date:** `2026-12-21`
- **Difficulty:** Hard
- **LeetCode Link:** [Check if an Original String Exists Given Two Encoded Strings](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/)
- **Topics:** String, Dynamic Programming
- **Daily Folder:** [`daily_problems/2026-12-21/`](../../../daily_problems/2026-12-21/)
- **Topic Folder(s):**
  - [`topics/string/2060-check-if-an-original-string-exists-given-two-encoded-strings/`](../../string/2060-check-if-an-original-string-exists-given-two-encoded-strings/)
  - [`topics/dynamic-programming/2060-check-if-an-original-string-exists-given-two-encoded-strings/`](../../dynamic-programming/2060-check-if-an-original-string-exists-given-two-encoded-strings/)

---

## Problem Statement

An original string of lowercase English letters can be encoded by:
1. Arbitrarily splitting it into a sequence of non-empty substrings.
2. Arbitrarily choosing some elements and replacing each with **its length** (as a numeric string).
3. Concatenating the sequence into the encoded string.

Given two encoded strings `s1` and `s2` containing lowercase English letters and digits `'1'-'9'`, return `true` if there exists **at least one** original string that could be encoded as both `s1` and `s2`. Otherwise return `false`.

> **Key Note:** The number of consecutive digits in `s1` and `s2` never exceeds `3`.

### Examples

**Example 1:**
```text
Input:  s1 = "internationalization", s2 = "i18n"
Output: true
Explanation: "internationalization" matches s1 directly and matches s2 as "i" + (18 chars) + "n".
```

**Example 2:**
```text
Input:  s1 = "l123e", s2 = "44"
Output: true
Explanation: "leetcode" -> ["l","1","2","3","e"] == "l123e", and ["4","4"] == "44".
```

**Example 3:**
```text
Input:  s1 = "a5b", s2 = "c5b"
Output: false
Explanation: The first character must be 'a' (from s1) and 'c' (from s2) — contradiction.
```

### Constraints
- `1 <= s1.length, s2.length <= 40`
- `s1` and `s2` consist only of digits `1-9` (no `'0'`) and lowercase English letters.
- No more than `3` consecutive digits appear in either string.

---

## Key Intuition

The tricky part of this problem is that **consecutive digits can be grouped arbitrarily**:
- `"1"` → `1` wildcard char
- `"12"` → `1 + 2 = 3` **or** `12` wildcard chars
- `"123"` → `1+2+3 = 6`, `12+3 = 15`, `1+23 = 24`, **or** `123` wildcard chars

Instead of actually generating candidate original strings (which would be astronomical — `a`..`z` raised to length 1000+), notice we only ever care about:
1. Where we are in `s1`: index `i`
2. Where we are in `s2`: index `j`
3. The **signed length offset** `diff`:
   $$\text{diff} = (\text{expanded length consumed from } s_1) - (\text{expanded length consumed from } s_2)$$

Think of `diff` as **unmatched wildcards owed**:
- `diff == 0`: Both prefixes have the exact same expanded length so far.
- `diff > 0`: `s1` is ahead by `diff` wildcard characters — `s2` must consume `diff` characters to catch up.
- `diff < 0`: `s2` is ahead by `-diff` wildcard characters — `s1` must consume `-diff` characters to catch up.

### Why `|diff|` Is Bounded by 999
Because we **always advance the side that is behind** (`diff > 0` advances `j`; `diff < 0` advances `i`):
- If `diff <= 0`, expanding up to 3 digits in `s1` adds at most `999`, so `diff_new <= 999`.
- If `diff >= 0`, expanding up to 3 digits in `s2` subtracts at most `999`, so `diff_new >= -999`.

Even without manual pruning, the state space is mathematically trapped inside `diff ∈ [-999, 999]`.

---

## Approaches

### Approach 1: Brute Force DFS on Tokenized Streams (No Memoization)
- First split `s1` and `s2` into alternating tokens: single letters (`str`) and digit runs pre-expanded into tuples of possible sums (e.g., `"123"` → `(6, 15, 24, 123)`).
- Run pure recursive backtracking DFS on `(i, j, diff)` with zero memoization.
- **Why it falls short:** Multiple digit grouping paths can reach the exact same `(i, j, diff)` state, causing exponential re-computation on long inputs with many digit runs.

### Approach 2: Top-Down Dynamic Programming (Memoized DFS)
- Work directly on raw string indices `(i, j, diff)` using `@lru_cache(None)`.
- When reading a digit run starting at `i`, try consuming 1, 2, or 3 consecutive digits as a single number `val` (which naturally generates *every* partition sum across recursive calls — e.g., consuming `"1"` then `"2"` then `"3"` adds `1 + 2 + 3 = 6`, consuming `"12"` then `"3"` adds `15`, etc.!).
- **Why it works cleanly:** Caches every `(i, j, diff)` triple once, cutting exponential backtracking down to polynomial time in `n * m * D`.

### Approach 3: Bottom-Up Iterative DP (Reachable Diff Sets)
- Notice every valid transition **strictly increases `i + j`**:
  - Matching two letters moves `(i, j) -> (i + 1, j + 1)` (`+2`).
  - Consuming a letter on the lagging side moves `+1`.
  - Consuming 1–3 digits moves `+1`, `+2`, or `+3`.
- Therefore, iterating `for i in range(n + 1): for j in range(m + 1):` is a guaranteed topological order!
- `dp[i][j]` stores only the **actually reachable** `diff` values at `(i, j)`, starting with `dp[0][0] = {0}`.
- Final answer: `0 in dp[n][m]`.
- Eliminates recursion depth overhead and skips completely unreachable states.

---

## Dry Run Trace: `s1 = "l123e"`, `s2 = "44"`

1. Start: `(i=0, j=0, diff=0)`
2. `s1[0] = 'l'` (alpha), `s2[0] = '4'` (digit). Expand `s2` with `val = 4`:
   - `(0, 1, -4)`
3. `diff = -4 < 0`, `s1[0] = 'l'` (alpha). Advance `i`:
   - `(1, 1, -3)`
4. `diff = -3 < 0`, `s1[1:] = "123"`. Branch over `val ∈ {1, 12, 123}`:
   - Choosing `val = 1` → `(2, 1, -2)`
5. `diff = -2 < 0`, `s1[2:] = "23"`. Choose `val = 2`:
   - `(3, 1, 0)`
6. `diff = 0`, `s1[3] = '3'`, `s2[1] = '4'`. Expand `s1` with `val = 3`:
   - `(4, 1, +3)`
7. `diff = +3 > 0`, `s2[1] = '4'`. Expand `s2` with `val = 4`:
   - `(4, 2, -1)`
8. `diff = -1 < 0`, `s1[4] = 'e'` (alpha). Advance `i`:
   - `(5, 2, 0)` ✅
9. `i == len(s1) == 5` and `j == len(s2) == 2` and `diff == 0` → **`True`**!

---

## Edge Cases Considered

1. **No `'0'` in input:** Because digits are strictly `1-9`, every remaining character in either string contributes `>= 1` length — if one string ends while `diff == 0` and the other hasn't, it's immediately `False`.
2. **Leading/trailing digits vs letters:** Handled uniformly by `diff`.
3. **Both pointers on digits when `diff == 0`:** We only branch on `s1` (not both sides) to avoid duplicate work; the next step (`diff > 0`) immediately branches on `s2`.
4. **Identical numeric strings with different splits:** e.g., `"123"` vs `"6"`, `"15"`, `"24"`, `"123"` all return `True`.
5. **Maximum 3-digit runs:** e.g., `"a999b999c"` — verified `|diff| <= 999` holds without overflow or timeout.

---

## Complexity Comparison

| Approach | Time Complexity | Space Complexity | Notes |
| --- | --- | --- | --- |
| 1. Brute Force DFS (tokenized) | Exponential | `O(n + m)` | Simple backtracking; too slow on long stress inputs |
| 2. Top-Down Memoized DP | `O(n · m · D)` | `O(n · m · D)` | Cleanest DP formulation (`D <= 1999`) |
| 3. Bottom-Up Iterative DP | `O(n · m · D)` | `O(n · m · D)` | Default `possiblyEquals`; no recursion, stores only reachable states |

## Running Tests Locally

```bash
python3 solution.py
```
