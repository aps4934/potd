# 1301. Number of Paths with Max Score

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231301-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1301_3d.svg" alt="3D visual solution for #1301 Number of Paths with Max Score" width="100%" />
</p>

- **LeetCode Link:** [Number of Paths with Max Score](https://leetcode.com/problems/number-of-paths-with-max-score/)
- **Topics:** Array, Dynamic Programming, Matrix
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> DP state `(r, c)` stores a pair `(maxScore, numberOfPaths)` combining the 3 forward neighbors `(r+1,c), (r,c+1), (r+1,c+1)`.

### How the Optimal Approach Works
Walk backwards from `'S'` `(n-1,n-1)` to `'E'` `(0,0)`. Take the highest neighbor score and sum counts of all neighbors tied for it (mod `10^9+7`).

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `pathsWithMaxScore_memo()`
- Approach 1: Top-down memoized DP. Time O(n^2), Space O(n^2).

### Approach 2 — `pathsWithMaxScore_2d()`
- Approach 2: Bottom-up 2D DP. Time O(n^2), Space O(n^2).

### Approach 3 — `pathsWithMaxScore()` ⭐ Optimal
- Approach 3: Space-optimized 1D rolling row DP. Time O(n^2), Space O(n).

---

## Pseudocode

```text
FUNCTION pathsWithMaxScore(board):
  score[n-1][n-1] = 0; ways[n-1][n-1] = 1
  FOR r FROM n-1 DOWNTO 0:
    FOR c FROM n-1 DOWNTO 0:
      IF board[r][c] == 'X' OR (r,c)==(n-1,n-1): CONTINUE
      best = max score among (r+1,c), (r,c+1), (r+1,c+1)
      IF no valid neighbor: CONTINUE
      score[r][c] = best + digit(board[r][c])
      ways[r][c] = sum(ways of neighbors with score == best) MOD 1e9+7
  RETURN [score[0][0], ways[0][0]]
```

---

## Dry Run Example

> [!TIP]
> `["E23","2X2","12S"]` → optimal path collects `2+3+2=7` in `1` way → `[7, 1]`.

---

## Edge Cases & Pitfalls

Blocked `'E'` returns `[0, 0]` (never `[-1, 0]`); take `% (10**9 + 7)` on every addition.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Top-down Memo DP | `O(n^2)` | `O(n^2)` |
| 2. Bottom-up 2D DP | `O(n^2)` | `O(n^2)` |
| 3. Rolling 1D DP | `O(n^2)` | `O(n)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
