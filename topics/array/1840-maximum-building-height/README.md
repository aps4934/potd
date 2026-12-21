# 1840. Maximum Building Height

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231840-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1840_3d.svg" alt="3D visual solution for #1840 Maximum Building Height" width="100%" />
</p>

- **LeetCode Link:** [Maximum Building Height](https://leetcode.com/problems/maximum-building-height/)
- **Topics:** Array, Math, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Slope `<= 1` means each restriction constrains neighbors from BOTH sides: left-to-right AND right-to-left.

### How the Optimal Approach Works
Inject `[1, 0]` (and `[n, n-1]` if missing), clamp heights forward then backward, then compute peak between adjacent pairs: `(h1 + h2 + id2 - id1) // 2`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `maxBuilding_formula()`
- Approach 1: Two-pass constraint propagation + max/diff formula. Time O(r log r), Space O(r).

### Approach 2 — `maxBuilding_explicit()`
- Approach 2: Separate id/height arrays + mid-point peak. Time O(r log r), Space O(r).

### Approach 3 — `maxBuilding()` ⭐ Optimal
- Approach 3: Optimal in-place clean two-pass sweep. Time O(r log r), Space O(r).

---

## Pseudocode

```text
FUNCTION maxBuilding(n, restrictions):
  Add [1, 0] and (if missing) [n, n - 1]
  SORT restrictions BY id ASC
  Forward pass:  h[i] = MIN(h[i], h[i-1] + (id[i] - id[i-1]))
  Backward pass: h[i] = MIN(h[i], h[i+1] + (id[i+1] - id[i]))
  ans = 0
  FOR each adjacent pair (i-1, i):
    peak = (h[i-1] + h[i] + id[i] - id[i-1]) DIV 2
    ans = MAX(ans, peak)
  RETURN ans
```

---

## Dry Run Example

> [!TIP]
> `n=5, [[2,1],[4,1]]` → clamped peaks reach height `2`.

---

## Edge Cases & Pitfalls

Empty `restrictions=[]` → return `n - 1`; don't forget `[1, 0]`!

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Two-pass + abs formula | `O(r log r)` | `O(r)` |
| 2. Separate arrays | `O(r log r)` | `O(r)` |
| 3. Compact midpoint sweep | `O(r log r)` | `O(r)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
