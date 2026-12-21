# 5. Longest Palindromic Substring

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%235-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc5_3d.svg" alt="3D visual solution for #5 Longest Palindromic Substring" width="100%" />
</p>

- **LeetCode Link:** [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)
- **Topics:** Two Pointers, String, Dynamic Programming
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> A palindrome mirrors around either a single character `(i, i)` or a gap `(i, i+1)` — Manacher reuses prior mirrors for O(n).

### How the Optimal Approach Works
Transform `s` with `#` separators so odd and even palindromes become uniform odd-length expansions; reuse `p[2*center - i]` inside `[center, right]`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `longestPalindrome_dp()`
- Approach 1: 2D DP table dp[l][r]. Time O(n^2), Space O(n^2).

### Approach 2 — `longestPalindrome_expand()`
- Approach 2: Expand around center. Time O(n^2), Space O(1).

### Approach 3 — `longestPalindrome()` ⭐ Optimal
- Approach 3: Optimal Manacher's Algorithm. Time O(n), Space O(n).

---

## Pseudocode

```text
Transform s -> '^#' + '#'.join(s) + '#$'
Maintain rightmost palindrome [center, right]
Expand mirror radius p[i] -> return longest slice
```

---

## Dry Run Example

> [!TIP]
> s = `"babad"` → centers `1` (`"bab"`) and `2` (`"aba"`) both give max length `3`.

---

## Edge Cases & Pitfalls

Single character `"a"`; even-length palindrome `"cbbd"` → `"bb"`; all same characters.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. 2D DP | `O(n^2)` | `O(n^2)` |
| 2. Expand Center | `O(n^2)` | `O(1)` |
| 3. Manacher's | **`O(n)`** | `O(n)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
