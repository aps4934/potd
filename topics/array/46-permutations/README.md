# 46. Permutations

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2346-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc46_3d.svg" alt="3D visual solution for #46 Permutations" width="100%" />
</p>

- **LeetCode Link:** [Permutations](https://leetcode.com/problems/permutations/)
- **Topics:** Array, Backtracking
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Each recursion depth fixes one position by swapping any remaining element into `idx`, then restoring it.

### How the Optimal Approach Works
Swap `arr[idx]` with `arr[i]` for `i in idx..n-1`, recurse on `idx + 1`, then swap back (backtrack).

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `permute_used()`
- Approach 1: Backtracking with used[] array. Time O(n · n!), Space O(n).

### Approach 2 — `permute_iterative()`
- Approach 2: Iterative insertion. Time O(n · n!), Space O(n · n!).

### Approach 3 — `permute()` ⭐ Optimal
- Approach 3: Optimal in-place swap backtracking. Time O(n · n!), Space O(n) aux.

---

## Pseudocode

```text
FUNCTION bt(idx):
  IF idx == n: record copy(nums); RETURN
  FOR i FROM idx TO n - 1:
    SWAP(nums[idx], nums[i])
    bt(idx + 1)
    SWAP(nums[idx], nums[i])
```

---

## Dry Run Example

> [!TIP]
> `[1,2,3]` → `3! = 6` permutations generated in-place with `O(n)` call stack.

---

## Edge Cases & Pitfalls

Always copy `arr[:]` at base case; restore swaps cleanly.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. used[] backtracking | `O(n · n!)` | `O(n)` |
| 2. Iterative insert | `O(n · n!)` | `O(n · n!)` |
| 3. In-place swap | **`O(n · n!)`** | **`O(n)`** aux |

---

## Run Tests Locally

```bash
python3 solution.py
```
