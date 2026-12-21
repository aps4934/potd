# 3. Longest Substring Without Repeating Characters

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc3_3d.svg" alt="3D visual solution for #3 Longest Substring Without Repeating Characters" width="100%" />
</p>

- **LeetCode:** [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- **Topics:** Hash Table, String, Sliding Window
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Slide window `[l..r]`, jumping `l = max(l, last[s[r]] + 1)` on repeat so every character is visited **once**.

---

## Pseudocode

```text
last = map(); l = 0; best = 0
FOR r, ch IN enumerate(s):
  IF ch IN last AND last[ch] >= l: l = last[ch] + 1
  last[ch] = r
  best = MAX(best, r - l + 1)
RETURN best
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(Σ)` |
| 2. Window + Set | `O(n)` | `O(Σ)` |
| 3. Last-seen jump | **`O(n)`** | `O(Σ)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
