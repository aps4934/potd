# 14. Longest Common Prefix

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2314-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc14_3d.svg" alt="3D visual solution for #14 Longest Common Prefix" width="100%" />
</p>

- **LeetCode Link:** [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/)
- **Topics:** String, Trie
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Stop at the very first column `i` where any string differs or ends — no wasted comparisons.

### How the Optimal Approach Works
Scan index `i` of `strs[0]`, verifying every `s[i] == strs[0][i]`. Return `strs[0][:i]` on first mismatch.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `longestCommonPrefix_horizontal()`
- Approach 1: Horizontal shrinking prefix. Time O(S), Space O(1).

### Approach 2 — `longestCommonPrefix_sort()`
- Approach 2: Compare lexicographically min & max strings. Time O(n log n · L), Space O(1).

### Approach 3 — `longestCommonPrefix()` ⭐ Optimal
- Approach 3: Optimal vertical character scan. Time O(S), Space O(1).

---

## Pseudocode

```text
FOR i = 0..len(strs[0])-1:
  FOR s IN strs[1:]:
    IF i >= len(s) OR s[i] != strs[0][i]: RETURN strs[0][:i]
RETURN strs[0]
```

---

## Dry Run Example

> [!TIP]
> `["flower","flow","flight"]` → `i=0 ('f')` ok, `i=1 ('l')` ok, `i=2 ('o'!='i')` → `"fl"`.

---

## Edge Cases & Pitfalls

Single string `["a"]`; empty string inside list; no common prefix → `""`.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Horizontal shrink | `O(S)` | `O(1)` |
| 2. Min/Max compare | `O(S)` | `O(1)` |
| 3. Vertical scan | `O(S)` | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
