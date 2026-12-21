# 1967. Number of Strings That Appear as Substrings in Word

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--30-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Number of Strings That Appear as Substrings in Word](https://leetcode.com/problems/number-of-strings-that-appear-as-substrings-in-word/)
- **Topics:** Array, String
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/1967-number-of-strings-that-appear-as-substrings-in-word/`](../../array/1967-number-of-strings-that-appear-as-substrings-in-word/)
  - [`topics/string/1967-number-of-strings-that-appear-as-substrings-in-word/`](../../string/1967-number-of-strings-that-appear-as-substrings-in-word/)

<p align="center">
  <img src="assets/lc1967_3d.svg" alt="3D visual solution for #1967 Number of Strings That Appear as Substrings in Word" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Count how many strings in `patterns` occur as a contiguous substring inside `word`.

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

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
