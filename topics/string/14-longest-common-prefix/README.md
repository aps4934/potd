# 14. Longest Common Prefix

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc14_3d.svg" alt="3D visual solution for #14 Longest Common Prefix" width="100%" />
</p>

- **LeetCode:** [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/)
- **Topics:** String, Trie
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Find the longest starting substring shared by every string — vertical column scan stops at the very first mismatch.

---

## Pseudocode

```text
FOR i = 0..len(strs[0])-1:
  FOR s IN strs[1:]:
    IF i >= len(s) OR s[i] != strs[0][i]: RETURN strs[0][:i]
RETURN strs[0]
```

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
