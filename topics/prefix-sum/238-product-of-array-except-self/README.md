# 238. Product of Array Except Self

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%23238-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc238_3d.svg" alt="3D visual solution for #238 Product of Array Except Self" width="100%" />
</p>

- **LeetCode Link:** [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)
- **Topics:** Array, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Split the product into everything strictly LEFT of `i` times everything strictly RIGHT of `i` — zero division.

### How the Optimal Approach Works
First pass writes prefix products directly into `ans[i]`; backward pass multiplies each `ans[i]` by running suffix product.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `productExceptSelf_arrays()`
- Approach 1: Separate prefix & suffix arrays. Time O(n), Space O(n).

### Approach 2 — `productExceptSelf_zeros()`
- Approach 2: Zero-count & total product (reference). Time O(n), Space O(1) extra.

### Approach 3 — `productExceptSelf()` ⭐ Optimal
- Approach 3: Optimal O(1) extra space two-pass. Time O(n), Space O(1) extra.

---

## Pseudocode

```text
pref = 1
FOR i = 0..n-1: ans[i] = pref; pref *= nums[i]
suf = 1
FOR i = n-1..0: ans[i] *= suf; suf *= nums[i]
```

---

## Dry Run Example

> [!TIP]
> `[1,2,3,4]` → prefix `[1,1,2,6]` × suffix `[24,12,4,1]` = `[24,12,8,6]`.

---

## Edge Cases & Pitfalls

Input containing one or more zeros (`[-1,1,0,-3,3]` → `[0,0,9,0,0]`) works effortlessly without dividing!

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Prefix/Suffix arrays | `O(n)` | `O(n)` |
| 2. Zero-count split | `O(n)` | `O(1)` extra |
| 3. Two-pass in-place | **`O(n)`** | **`O(1)`** extra |

---

## Run Tests Locally

```bash
python3 solution.py
```
