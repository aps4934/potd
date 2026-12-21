# 242. Valid Anagram

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc242_3d.svg" alt="3D visual solution for #242 Valid Anagram" width="100%" />
</p>

- **LeetCode:** [Valid Anagram](https://leetcode.com/problems/valid-anagram/)
- **Topics:** Hash Table, String, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Two strings are anagrams iff their character frequency histograms are identical (`26`-bucket array in `O(n)` time, `O(1)` space).

---

## Pseudocode

```text
IF len(s) != len(t): RETURN FALSE
cnt[26] = 0
FOR i = 0..len(s)-1: cnt[s[i]-'a']++; cnt[t[i]-'a']--
RETURN all(c == 0 for c in cnt)
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Sort compare | `O(n log n)` | `O(n)` |
| 2. Counter map | `O(n)` | `O(Σ)` |
| 3. 26-bucket array | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
