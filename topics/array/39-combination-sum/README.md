# 39. Combination Sum

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2339-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc39_3d.svg" alt="3D visual solution for #39 Combination Sum" width="100%" />
</p>

- **LeetCode Link:** [Combination Sum](https://leetcode.com/problems/combination-sum/)
- **Topics:** Array, Backtracking
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Sorting lets you `break` the entire remaining loop as soon as `cands[i] > rem`.

### How the Optimal Approach Works
Pass `i` (not `i + 1`) to allow unlimited reuse of `cands[i]`, while never stepping backwards to avoid duplicate permutations.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `combinationSum_take_skip()`
- Approach 1: Binary take/skip recursion. Exponential, Space O(target).

### Approach 2 — `combinationSum_dp()`
- Approach 2: Unbounded knapsack DP building combinations. Time O(n · T · #sol).

### Approach 3 — `combinationSum()` ⭐ Optimal
- Approach 3: Sorted backtracking with early break pruning.

---

## Pseudocode

```text
SORT candidates
FUNCTION bt(start, rem, path):
  IF rem == 0: record copy(path); RETURN
  FOR i FROM start TO n - 1:
    IF candidates[i] > rem: BREAK
    path.push(candidates[i])
    bt(i, rem - candidates[i], path)  // reuse i!
    path.pop()
```

---

## Dry Run Example

> [!TIP]
> `[2,3,6,7], target=7` → `[2,2,3]` and `[7]`.

---

## Edge Cases & Pitfalls

Unreachable target → `[]`; always copy `path[:]` when recording a solution.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Take/Skip DFS | Exponential | `O(T)` |
| 2. Unbounded DP | `O(n·T·#sol)` | `O(T·#sol)` |
| 3. Pruned Backtracking | Exponential (pruned) | `O(T)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
