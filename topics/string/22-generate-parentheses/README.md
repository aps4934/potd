# 22. Generate Parentheses

<p align="center">
  <img src="https://img.shields.io/badge/Phase_1-Classic-0ea5e9?style=for-the-badge" alt="Phase 1" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc22_3d.svg" alt="3D visual solution for #22 Generate Parentheses" width="100%" />
</p>

- **LeetCode:** [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/)
- **Topics:** String, Dynamic Programming, Backtracking
- **Code:** [`solution.py`](solution.py) (3 unique tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Core Idea

Generate all valid length-`2n` parentheses strings (Catalan count `C_n`) by adding `'('` while `open < n` and `')'` while `close < open`.

---

## Pseudocode

```text
FUNCTION bt(path, open, close):
  IF len(path) == 2*n: add path; RETURN
  IF open < n: bt(path + '(', open + 1, close)
  IF close < open: bt(path + ')', open, close + 1)
```

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Catalan DP | `O(C_n · n)` | `O(C_n · n)` |
| 2. Iterative BFS | `O(C_n · n)` | `O(C_n · n)` |
| 3. Backtracking | **`O(C_n · n)`** | **`O(n)`** aux |

---

## Run Tests Locally

```bash
python3 solution.py
```
