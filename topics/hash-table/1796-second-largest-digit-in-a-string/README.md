# 1796. Second Largest Digit in a String

<p align="center">
  <img src="https://img.shields.io/badge/Date-2027--01--02-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topics-Hash_Table_%7C_String-8b5cf6?style=for-the-badge" alt="Hash Table and String" />
</p>

<p align="center">
  <img src="assets/second_largest_digit_hero_3d.jpg" alt="3D isometric illustration of LeetCode 1796 showing alphanumeric stream 'dfa12321afd' with floating registers first=3 and second=2" width="100%" />
</p>

- **LeetCode Link:** [1796. Second Largest Digit in a String](https://leetcode.com/problems/second-largest-digit-in-a-string/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + 412 common, differential & `n = 500` stress tests)
- **Daily Folder:** [`daily_problems/2027-01-02/`](../../../daily_problems/2027-01-02/)
- **Topic Folder(s):**
  - [`topics/hash-table/1796-second-largest-digit-in-a-string/`](../../hash-table/1796-second-largest-digit-in-a-string/)
  - [`topics/string/1796-second-largest-digit-in-a-string/`](../../string/1796-second-largest-digit-in-a-string/)

---

## Problem Statement

Given an alphanumeric string `s`, return *the **second largest** numerical digit that appears in `s`, or `-1` if it does not exist*.

An **alphanumeric** string is a string consisting of lowercase English letters and digits.

> [!NOTE]
> The problem asks for the second largest **distinct** digit value, not the second largest occurrence! For `"abc1111"`, the set of digits is `{1}`, so there is **no** second largest digit and the answer is `-1`.

### Examples

| # | Input `s` | Distinct Digits | Largest (`first`) | Second Largest (`second`) | Output |
| :-: | :--- | :---: | :-: | :-: | :-: |
| 1 | `"dfa12321afd"` | `{1, 2, 3}` | `3` | `2` | `2` |
| 2 | `"abc1111"` | `{1}` | `1` | `—` | `-1` |
| 3 | `"abc"` | `{}` | `—` | `—` | `-1` |

**Constraints:** `1 <= s.length <= 500`, `s` consists only of lowercase English letters (`'a'..'z'`) and digits (`'0'..'9'`).

---

## Key Intuition: Strict Distinctness in Two Registers

<p align="center">
  <img src="assets/second_largest_digit_flow_3d.svg" alt="3D isometric state machine diagram for LeetCode 1796 tracking first and second largest digits" width="100%" />
</p>

1. **Digit Filtering:** Ignore every lowercase letter (`'a'..'z'`) and convert each digit character `'0' <= ch <= '9'` to its integer value `d = ord(ch) - ord('0')`.
2. **Two-Register Invariant (`second < first`):** Initialize `first = -1` and `second = -1`. As we scan left to right:
   - **New global maximum (`d > first`):** Demote the old maximum to runner-up (`second = first`) and promote `first = d`.
   - **Strict runner-up (`second < d < first`):** Update `second = d` while leaving `first` unchanged.
   - **Duplicate or smaller (`d == first` or `d <= second`):** Do nothing! Skipping `d == first` is what prevents `"11"` from setting `second = 1`.
3. **Final Answer:** After one pass, `second` holds the exact second largest distinct digit (or `-1` if fewer than 2 distinct digits appeared).

> [!IMPORTANT]
> Never write `elif d > second:` without checking `d < first` (or `d != first`). On `"abc1111"`, the second `'1'` equals `first`, so an unguarded `d > second` would wrongly overwrite `second` from `-1` to `1`.

### Algorithm Flowchart

```mermaid
flowchart TD
    A["Initialize first = -1, second = -1"] --> B{"Next char ch in s?"}
    B -- No --> C["Return second"]
    B -- Yes --> D{"Is '0' <= ch <= '9'?"}
    D -- No --> B
    D -- Yes --> E["d = ord(ch) - ord('0')"]
    E --> F{"d > first?"}
    F -- Yes --> G["second = first, first = d"]
    F -- No --> H{"second < d < first?"}
    H -- Yes --> I["second = d"]
    H -- No --> B
    G --> B
    I --> B
```

---

## 3 Approaches Compared

<p align="center">
  <img src="assets/approach_comparison_3d.svg" alt="3D isometric comparison of Collect and Sort, Hash Set + 9..0 Scan, and Optimal Two-Variable Single Pass" width="100%" />
</p>

### Approach 1 · Brute Force (Collect All Digits & Sort Descending)
- Extract every numeric digit into a list `digits`, sort it in descending order, and scan from index `1` for the first element strictly smaller than `digits[0]`.
- Straightforward baseline, but allocates **`O(n)`** memory and takes **`O(n log n)`** time when most characters are digits.

```python
class Solution:
    def secondHighest(self, s: str) -> int:
        digits = [int(ch) for ch in s if "0" <= ch <= "9"]
        if len(digits) < 2:
            return -1
        digits.sort(reverse=True)
        largest = digits[0]
        for d in digits[1:]:
            if d < largest:
                return d
        return -1
```

### Approach 2 · Better (Hash Set of Distinct Digits + `9..0` Scan)
- Insert every digit from `s` into a hash set `seen` (automatically deduplicating values; at most `10` elements). Then iterate `d` from `9` down to `0` and return the second digit found in `seen`.
- Runs in **`O(n)`** time and **`O(1)`** space (bounded by alphabet size `10`), while cleanly leveraging the `Hash Table` property.

```python
class Solution:
    def secondHighest(self, s: str) -> int:
        seen = set()
        for ch in s:
            if "0" <= ch <= "9":
                seen.add(ord(ch) - ord("0"))

        hits = 0
        for d in range(9, -1, -1):
            if d in seen:
                hits += 1
                if hits == 2:
                    return d
        return -1
```

### Approach 3 · Optimal (Single-Pass Two-Variable State Tracking) ⭐ Optimal
- Track `first` and `second` in a single pass with zero auxiliary containers or sorting.
- Achieves **`O(n)`** time and strict **`O(1)`** space (only two integer registers).

```python
class Solution:
    def secondHighest(self, s: str) -> int:
        first = -1
        second = -1
        for ch in s:
            if "0" <= ch <= "9":
                d = ord(ch) - ord("0")
                if d > first:
                    second = first
                    first = d
                elif second < d < first:
                    second = d
        return second
```

> [!TIP]
> Because `s` can also contain only `10` distinct digits (`0..9`), Approach 2's `seen` set can equivalently be replaced by a 10-bit integer bitmask (`mask |= 1 << d`) in low-level languages, whereas Approach 3 avoids even the second pass over `9..0`.

---

## Visual Dry Run (`s = "dfa12321afd"`)

```mermaid
flowchart LR
    S0["Start: (-1, -1)"] --> S1["'d','f','a': skip"]
    S1 --> S2["'1': d>first -> (1, -1)"]
    S2 --> S3["'2': d>first -> (2, 1)"]
    S3 --> S4["'3': d>first -> (3, 2)"]
    S4 --> S5["'2','1','a','f','d': no-op -> Return 2"]
```

| Step | Index `i` | `s[i]` | Digit `d` | Condition Matched | `(first, second)` After |
| :-: | :-: | :-: | :-: | :--- | :---: |
| `0` | `—` | `—` | `—` | Initial state | `(-1, -1)` |
| `1` | `0..2` | `'d','f','a'` | `—` | Non-digit skipped | `(-1, -1)` |
| `2` | `3` | `'1'` | `1` | `1 > -1` (`second = first; first = 1`) | `(1, -1)` |
| `3` | `4` | `'2'` | `2` | `2 > 1` (`second = 1; first = 2`) | `(2, 1)` |
| `4` | `5` | `'3'` | `3` | `3 > 2` (`second = 2; first = 3`) | `(3, 2)` |
| `5` | `6` | `'2'` | `2` | `2 < 3` and `2 <= second` (no-op) | `(3, 2)` |
| `6` | `7` | `'1'` | `1` | `1 <= second` (no-op) | `(3, 2)` |
| `7` | `8..10` | `'a','f','d'` | `—` | Non-digit skipped -> Return **`2`** | **`2`** |

---

<details>
<summary><b>Edge Cases &amp; Correctness Proof (click to expand)</b></summary>

1. **No digits (`s = "abc"`):** Neither `first` nor `second` is updated, returning `-1`.
2. **All identical digits (`s = "abc1111"` or `"000"`):** The first digit sets `first = d, second = -1`. Every subsequent occurrence has `d == first`, failing both `d > first` and `second < d < first`, so `second` remains `-1`.
3. **Zero as the second largest digit (`s = "09"` or `"ck077"`):** Initializing `second = -1` ensures `'0'` satisfies `-1 < 0 < 9` (or `0 > -1` first and later demoted when `'9'` arrives), returning `0` cleanly without confusing `0` with "not found".
4. **Loop Invariant Proof:**
   - **Invariant:** After processing prefix `s[0..i]`, let `U` be the set of distinct digits seen in `s[0..i]`. Then:
     - If `|U| == 0`: `first == -1` and `second == -1`.
     - If `|U| == 1`: `first == max(U)` and `second == -1`.
     - If `|U| >= 2`: `first == max(U)` and `second == max(U \ {first})`.
   - **Preservation:** When a new digit `d` arrives:
     - If `d > first`: `d` is strictly larger than every element in `U`, so the new max is `d` and the new second max is the previous `first` (which equals `-1` if `|U| == 0` and `max(U)` otherwise).
     - If `second < d < first`: `d` is strictly smaller than `first` and strictly larger than every element in `U \ {first}`, so `first` stays `max(U)` and `second` becomes `d`.
     - Otherwise `d == first` or `d <= second`: `d` is neither the largest nor strictly larger than the current runner-up, so both values remain valid.
   - **Termination:** At the end of `s`, `second` equals `-1` iff `|U| < 2`, and otherwise equals the second largest distinct digit.

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Collect & Sort Descending | `O(n log n)` | `O(n)` | Sorting | Stores all digit occurrences in a list |
| 2. Hash Set + `9..0` Scan | `O(n)` | `O(1)` (`<= 10`) | Hash Table | Deduplicates digits in a set, scans `9..0` |
| 3. **Two-Variable Single Pass** ⭐ | **`O(n)`** | **`O(1)`** | Single Pass | Optimal zero-allocation state tracking |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 12 common tests (3 approaches), 395 differential tests (all 3), and 5 max-constraint tests (n=500) passed!
```
