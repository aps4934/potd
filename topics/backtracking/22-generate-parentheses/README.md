# 22. Generate Parentheses

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2322-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc22_3d.svg" alt="3D visual solution for #22 Generate Parentheses" width="100%" />
</p>

- **LeetCode Link:** [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/)
- **Topics:** String, Dynamic Programming, Backtracking
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Only two legal moves maintain validity: add `'('` while `open < n`, add `')'` while `close < open`.

### How the Optimal Approach Works
Never allow `close > open` (that creates an unrecoverable `')'`). This prunes the entire search tree to exactly the Catalan count `C_n`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `generateParenthesis_dp()`
- Approach 1: Catalan DP decomposition '(' + A + ')' + B. Time O(C_n · n), Space O(C_n · n).

### Approach 2 — `generateParenthesis_bfs()`
- Approach 2: Iterative BFS level expansion. Time O(C_n · n), Space O(C_n · n).

### Approach 3 — `generateParenthesis()` ⭐ Optimal
- Approach 3: Classic backtracking DFS. Time O(C_n · n), Space O(n) aux.

---

## Pseudocode

```text
FUNCTION bt(path, open, close):
  IF len(path) == 2*n: add path; RETURN
  IF open < n: bt(path + '(', open + 1, close)
  IF close < open: bt(path + ')', open, close + 1)
```

---

## Dry Run Example

> [!TIP]
> n = 3 → 5 valid strings: `((()))`, `(()())`, `(())()`, `()(())`, `()()()`.

---

## Edge Cases & Pitfalls

n = 1 → `["()"]`; do not emit duplicates; keep `path` list and `join()` at leaf.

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
