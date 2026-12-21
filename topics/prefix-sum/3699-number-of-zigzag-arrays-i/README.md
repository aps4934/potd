# 3699. Number of ZigZag Arrays I

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%233699-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc3699_3d.svg" alt="3D visual solution for #3699 Number of ZigZag Arrays I" width="100%" />
</p>

- **LeetCode Link:** [Number of ZigZag Arrays I](https://leetcode.com/problems/number-of-zigzag-arrays-i/)
- **Topics:** Dynamic Programming, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Forbidden 3-term monotonic triples simply mean steps must **alternate** `up, down, up, down...`!

### How the Optimal Approach Works
Track `up[v]` (valid arrays ending at `v` via an upward step) and `down[v]`. Use prefix/suffix sums so each transition takes `O(m)` instead of `O(m²)` — plus symmetry cuts work in half!

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `zigZagArrays_brute()`
- Approach 1: Backtracking DFS (small inputs). Exponential.

### Approach 2 — `zigZagArrays_2d()`
- Approach 2: Explicit up[]/down[] prefix-sum DP. Time O(n · m), Space O(m).

### Approach 3 — `zigZagArrays()` ⭐ Optimal
- Approach 3: Optimal symmetry-reduced prefix-sum DP. Time O(n · m), Space O(m).

---

## Pseudocode

```text
FUNCTION zigZagArrays(n, l, r):
  m = r - l + 1
  up[0..m-1] = 1   // ending with an upward step
  REPEAT n - 1 TIMES:
    Compute suffix sums of up[]
    new_up[v] = sum(up[j] for j >= m - v)
    up = new_up
  RETURN (2 * sum(up)) MOD (10^9 + 7)
```

---

## Dry Run Example

> [!TIP]
> `n=3, l=4, r=5 (m=2)` → valid arrays `[4,5,4]` and `[5,4,5]` → `2`.

---

## Edge Cases & Pitfalls

Take `% (10**9 + 7)` at every step; handle `n == 1` → `m`.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Backtracking DFS | Exponential | `O(n)` |
| 2. Explicit up/down Prefix DP | `O(n · m)` | `O(m)` |
| 3. Symmetry-reduced Prefix DP | `O(n · m)` | `O(m)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
