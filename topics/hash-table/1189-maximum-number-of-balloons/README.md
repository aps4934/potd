# 1189. Maximum Number of Balloons

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--22-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Maximum Number of Balloons](https://leetcode.com/problems/maximum-number-of-balloons/)
- **Topics:** Hash Table, String, Counting
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/hash-table/1189-maximum-number-of-balloons/`](../../hash-table/1189-maximum-number-of-balloons/)
  - [`topics/string/1189-maximum-number-of-balloons/`](../../string/1189-maximum-number-of-balloons/)
  - [`topics/counting/1189-maximum-number-of-balloons/`](../../counting/1189-maximum-number-of-balloons/)

<p align="center">
  <img src="assets/lc1189_3d.svg" alt="3D visual solution for #1189 Maximum Number of Balloons" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Count frequencies of `b, a, l, o, n` in `text` and return `min(cnt['b'], cnt['a'], cnt['l']//2, cnt['o']//2, cnt['n'])`.

---

## Pseudocode

```text
FUNCTION maxNumberOfBalloons(text):
  Count occurrences of each char in text
  RETURN MIN(cnt['b'], cnt['a'], cnt['l'] DIV 2, cnt['o'] DIV 2, cnt['n'])
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Simulation | `O(n)` | `O(1)` |
| 2. Counter ratio | `O(n)` | `O(1)` |
| 3. 5-variable scan | `O(n)` | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
