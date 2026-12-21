# 42. Trapping Rain Water

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%2342-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Hard-ef4444?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc42_3d.svg" alt="3D visual solution for #42 Trapping Rain Water" width="100%" />
</p>

- **LeetCode Link:** [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)
- **Topics:** Array, Two Pointers, Dynamic Programming, Stack, Monotonic Stack
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Water at index `i` equals `min(leftMax, rightMax) - height[i]`. Comparing `h[l] < h[r]` guarantees `lMax` is the true bottleneck.

### How the Optimal Approach Works
Keep two pointers inward from both ends. Move the smaller side, updating its running max and accumulating trapped water.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `trap_dp()`
- Approach 1: Prefix/Suffix max arrays. Time O(n), Space O(n).

### Approach 2 — `trap_stack()`
- Approach 2: Monotonic decreasing stack. Time O(n), Space O(n).

### Approach 3 — `trap()` ⭐ Optimal
- Approach 3: Optimal two pointers. Time O(n), Space O(1).

---

## Pseudocode

```text
l=0, r=n-1, lMax=0, rMax=0, water=0
WHILE l < r:
  IF h[l] < h[r]:
    lMax = MAX(lMax, h[l]); water += lMax - h[l]; l++
  ELSE:
    rMax = MAX(rMax, h[r]); water += rMax - h[r]; r--
RETURN water
```

---

## Dry Run Example

> [!TIP]
> `[4,2,0,3,2,5]` → traps `2 + 4 + 1 + 2 = 9` units.

---

## Edge Cases & Pitfalls

Empty array `[]` or length `< 3` → `0`; strictly increasing/decreasing bars trap `0`.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Prefix/Suffix DP | `O(n)` | `O(n)` |
| 2. Monotonic Stack | `O(n)` | `O(n)` |
| 3. Two Pointers | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
