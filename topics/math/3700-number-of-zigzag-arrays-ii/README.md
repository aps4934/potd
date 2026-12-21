# 3700. Number of ZigZag Arrays II

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%233700-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc3700_3d.svg" alt="3D visual solution for #3700 Number of ZigZag Arrays II" width="100%" />
</p>

- **LeetCode Link:** [Number of ZigZag Arrays II](https://leetcode.com/problems/number-of-zigzag-arrays-ii/)
- **Topics:** Math, Dynamic Programming
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> When `n` is huge, the exact same symmetry recurrence from #3699 is linear — solve it in `O(m³ log n)` via **Matrix Exponentiation**!

### How the Optimal Approach Works
Define matrix `M[v][j] = 1` iff `v + j >= m` (combining `up_next[v] = sum_{u<v} down[u]` with `down[u] = up[m-1-u]`). Compute `2 * sum(M^(n-1) · ones) % MOD`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `zigZagArrays_dp2d()`
- Approach 1: Direct O(n · m^2) DP (for small n, m). Time O(n · m^2), Space O(m).

### Approach 2 — `zigZagArrays_prefix()`
- Approach 2: Symmetry + prefix-sum O(n · m) DP. Time O(n · m), Space O(m).

### Approach 3 — `zigZagArrays()` ⭐ Optimal
- Approach 3: Optimal Matrix Exponentiation using symmetry. Time O(m^3 log n), Space O(m^2).

---

## Pseudocode

```text
FUNCTION zigZagArrays(n, l, r):
  m = r - l + 1
  IF n == 1: RETURN m
  Build m x m matrix M where M[v][j] = 1 iff (v + j >= m)
  vec = M^(n - 1) * [1, 1, ..., 1]^T
  RETURN (2 * sum(vec)) MOD (10^9 + 7)
```

---

## Dry Run Example

> [!TIP]
> `n=3, l=1, r=3 (m=3)` → `M^2 · [1,1,1] = [0,2,3]` → `2 * (0+2+3) = 10`.

---

## Edge Cases & Pitfalls

Handle `n == 1` → `m`; keep matrix multiplication modulo `10**9 + 7`.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Direct 2D DP | `O(n · m^2)` | `O(m)` |
| 2. Symmetry + Prefix DP | `O(n · m)` | `O(m)` |
| 3. Matrix Exponentiation | **`O(m^3 log n)`** | `O(m^2)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
