# 125. Valid Palindrome

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%23125-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc125_3d.svg" alt="3D visual solution for #125 Valid Palindrome" width="100%" />
</p>

- **LeetCode Link:** [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)
- **Topics:** Two Pointers, String
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Skip non-alphanumeric characters on the fly with two inward pointers — zero extra memory.

### How the Optimal Approach Works
Advance `l` and retreat `r` over punctuation/spaces, then compare `s[l].lower() == s[r].lower()`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `isPalindrome_clean()`
- Approach 1: Filter + reverse compare. Time O(n), Space O(n).

### Approach 2 — `isPalindrome_rec()`
- Approach 2: Filtered recursive check. Time O(n), Space O(n).

### Approach 3 — `isPalindrome()` ⭐ Optimal
- Approach 3: Optimal in-place two pointers. Time O(n), Space O(1).

---

## Pseudocode

```text
l = 0; r = len(s) - 1
WHILE l < r:
  SKIP non-alnum at l, r
  IF lower(s[l]) != lower(s[r]): RETURN FALSE
  l++; r--
RETURN TRUE
```

---

## Dry Run Example

> [!TIP]
> `"A man, a plan, a canal: Panama"` → matches all letters → `True`.

---

## Edge Cases & Pitfalls

Whitespace-only `" "` → `True`; digits count as alphanumeric (`isalnum()`)!

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Filter + slice | `O(n)` | `O(n)` |
| 2. Filtered pointer check | `O(n)` | `O(n)` |
| 3. In-place two pointers | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
