# 78. Subsets

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2378-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc78_3d.svg" alt="3D visual solution for #78 Subsets" width="100%" />
</p>

- **LeetCode Link:** [Subsets](https://leetcode.com/problems/subsets/)
- **Topics:** Array, Backtracking, Bit Manipulation
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Each integer `mask ∈ [0, 2^n)` uniquely encodes one subset via its `n` binary bits.

### How the Optimal Approach Works
Bit `i` of `mask` is `1` iff `nums[i]` is included in that subset — zero recursion overhead.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `subsets_backtrack()`
- Approach 1: Recursive backtracking. Time O(n · 2^n), Space O(n).

### Approach 2 — `subsets_iterative()`
- Approach 2: Iterative cascading doubling. Time O(n · 2^n), Space O(n · 2^n).

### Approach 3 — `subsets()` ⭐ Optimal
- Approach 3: Bitmask enumeration (0..2^n-1). Time O(n · 2^n), Space O(1) aux.

---

## Pseudocode

```text
FOR mask FROM 0 TO (1 << n) - 1:
  subset = [nums[i] for i in 0..n-1 if (mask >> i) & 1]
  res.append(subset)
```

---

## Dry Run Example

> [!TIP]
> `[1,2,3]` → `mask=0..7` emits all `2^3 = 8` subsets.

---

## Edge Cases & Pitfalls

Empty list `[]` → `[[]]`; works cleanly for distinct inputs.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Backtracking | `O(n · 2^n)` | `O(n)` |
| 2. Iterative doubling | `O(n · 2^n)` | `O(n · 2^n)` |
| 3. Bitmask loop | **`O(n · 2^n)`** | **`O(1)`** aux |

---

## Run Tests Locally

```bash
python3 solution.py
```
