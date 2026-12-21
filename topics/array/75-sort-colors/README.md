# 75. Sort Colors

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2375-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc75_3d.svg" alt="3D visual solution for #75 Sort Colors" width="100%" />
</p>

- **LeetCode Link:** [Sort Colors](https://leetcode.com/problems/sort-colors/)
- **Topics:** Array, Two Pointers, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Partition into 3 regions in a single pass: `[0..lo-1]` all `0`s, `[lo..mid-1]` all `1`s, `[hi+1..n-1]` all `2`s.

### How the Optimal Approach Works
When swapping `a[mid]` with `a[hi]`, **do NOT increment `mid`** — the newly arrived element from `hi` is still uninspected!

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `sortColors_count()`
- Approach 1: Two-pass counting sort. Time O(n), Space O(1).

### Approach 2 — `sortColors_builtin()`
- Approach 2: Comparison sort (baseline). Time O(n log n), Space O(n).

### Approach 3 — `sortColors()` ⭐ Optimal
- Approach 3: Optimal one-pass Dutch National Flag. Time O(n), Space O(1).

---

## Pseudocode

```text
lo = mid = 0; hi = n - 1
WHILE mid <= hi:
  IF a[mid] == 0: swap(a[lo++], a[mid++])
  ELSE IF a[mid] == 1: mid++
  ELSE: swap(a[mid], a[hi--])
```

---

## Dry Run Example

> [!TIP]
> `[2,0,2,1,1,0]` → converges to `[0,0,1,1,2,2]` in 6 steps.

---

## Edge Cases & Pitfalls

Single element; all same color; advancing `mid` after swapping with `hi` is the #1 bug.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Counting sort (2-pass) | `O(n)` | `O(1)` |
| 2. Built-in sort | `O(n log n)` | `O(n)` |
| 3. Dutch National Flag (1-pass) | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
