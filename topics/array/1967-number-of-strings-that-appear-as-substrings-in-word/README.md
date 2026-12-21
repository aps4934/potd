# 1967. Number of Strings That Appear as Substrings in Word

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231967-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1967_3d.svg" alt="3D visual solution for #1967 Number of Strings That Appear as Substrings in Word" width="100%" />
</p>

- **LeetCode Link:** [Number of Strings That Appear as Substrings in Word](https://leetcode.com/problems/number-of-strings-that-appear-as-substrings-in-word/)
- **Topics:** Array, String
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Check whether each pattern appears as a contiguous substring inside `word`.

### How the Optimal Approach Works
Compare sliding match, linear KMP matcher (LPS array avoids backtracking), and Python's fast C substring scan (`p in word`).

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `numOfStrings_naive()`
- Approach 1: Manual sliding window match. Time O(P · W · L), Space O(1).

### Approach 2 — `numOfStrings_kmp()`
- Approach 2: KMP linear-time matcher per pattern. Time O(sum(L) + P · W), Space O(max L).

### Approach 3 — `numOfStrings()` ⭐ Optimal
- Approach 3: Idiomatic Python built-in `in` (fast C substring scan). Time O(P · W) worst.

---

## Pseudocode

```text
FUNCTION numOfStrings(patterns, word):
  count = 0
  FOR p IN patterns:
    IF kmpSearch(word, p) != -1: count++
  RETURN count
```

---

## Dry Run Example

> [!TIP]
> `["a","abc","bc","d"], "abc"` → `"a","abc","bc"` match → `3`.

---

## Edge Cases & Pitfalls

Duplicate patterns in `patterns` count separately (`["a","a","a"], "ab"` → `3`).

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Sliding match | `O(P · W · L)` | `O(1)` |
| 2. KMP per pattern | `O(sum L + P · W)` | `O(max L)` |
| 3. Built-in scan | `O(P · W)` avg | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
