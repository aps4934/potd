# 11. Container With Most Water

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2311-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc11_3d.svg" alt="3D visual solution for #11 Container With Most Water" width="100%" />
</p>

- **LeetCode Link:** [Container With Most Water](https://leetcode.com/problems/container-with-most-water/)
- **Topics:** Array, Two Pointers, Greedy
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Area is bounded by the *shorter* wall, so moving the taller wall can only shrink width without raising height.

### How the Optimal Approach Works
Start at `[0, n-1]`. Record `(r-l) * min(h[l], h[r])` and advance whichever side is shorter inward.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `maxArea_brute()`
- Approach 1: Check all pairs. Time O(n^2), Space O(1).

### Approach 2 — `maxArea_prune()`
- Approach 2: Two pointers skipping lower walls. Time O(n), Space O(1).

### Approach 3 — `maxArea()` ⭐ Optimal
- Approach 3: Classic greedy two pointers. Time O(n), Space O(1).

---

## Pseudocode

```text
l=0, r=n-1, best=0
WHILE l < r:
  best = MAX(best, (r - l) * MIN(h[l], h[r]))
  IF h[l] < h[r]: l++ ELSE: r--
RETURN best
```

---

## Dry Run Example

> [!TIP]
> h = `[1,8,6,2,5,4,8,3,7]` → `l=1 (8), r=8 (7)` gives width `7 × 7 = 49`.

---

## Edge Cases & Pitfalls

All equal heights; array of length 2 `[1, 1]` → `1`; zeros in array.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(1)` |
| 2. Pruned Two Pointers | `O(n)` | `O(1)` |
| 3. Greedy Two Pointers | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
