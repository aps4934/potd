# 1301. Number of Paths with Max Score

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--07--05-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Number of Paths with Max Score](https://leetcode.com/problems/number-of-paths-with-max-score/)
- **Topics:** Array, Dynamic Programming, Matrix
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/1301-number-of-paths-with-max-score/`](../../array/1301-number-of-paths-with-max-score/)
  - [`topics/dynamic-programming/1301-number-of-paths-with-max-score/`](../../dynamic-programming/1301-number-of-paths-with-max-score/)
  - [`topics/matrix/1301-number-of-paths-with-max-score/`](../../matrix/1301-number-of-paths-with-max-score/)

<p align="center">
  <img src="assets/lc1301_3d.svg" alt="3D visual solution for #1301 Number of Paths with Max Score" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

From bottom-right `'S'` to top-left `'E'` moving up, left, or up-left, find `[maxScore, numberOfMaxPaths mod 10^9+7]`.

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

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
