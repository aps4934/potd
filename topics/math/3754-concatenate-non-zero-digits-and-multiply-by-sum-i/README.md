# 3754. Concatenate Non-Zero Digits and Multiply by Sum I

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%233754-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc3754_3d.svg" alt="3D visual solution for #3754 Concatenate Non-Zero Digits and Multiply by Sum I" width="100%" />
</p>

- **LeetCode Link:** [Concatenate Non-Zero Digits and Multiply by Sum I](https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-i/)
- **Topics:** Math
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Walk digits right-to-left using a `place` multiplier (`1, 10, 100...`) to skip zeros cleanly in **`O(1)` space**.

### How the Optimal Approach Works
Every non-zero digit `d` adds `d * place` to `x`, multiplies `place *= 10`, and adds `d` to digit-sum `s`. Return `x * s`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `sumAndMultiply_string()`
- Approach 1: String filtering. Time O(d), Space O(d).

### Approach 2 — `sumAndMultiply_stack()`
- Approach 2: Digit stack (extract LSB->MSB, rebuild MSB->LSB). Time O(d), Space O(d).

### Approach 3 — `sumAndMultiply()` ⭐ Optimal
- Approach 3: Optimal O(1) space place-value accumulation. Time O(d), Space O(1).

---

## Pseudocode

```text
FUNCTION sumAndMultiply(n):
  x = 0; place = 1; s = 0
  WHILE n > 0:
    d = n MOD 10
    IF d != 0:
      x = x + d * place
      place = place * 10
      s = s + d
    n = n DIV 10
  RETURN x * s
```

---

## Dry Run Example

> [!TIP]
> `n=10203004` → non-zero digits `1,2,3,4` → `x=1234, sum=10` → `12340`.

---

## Edge Cases & Pitfalls

`n = 0` → `x = 0, sum = 0` → `0`; use `long long` in C11 since `x * sum` can exceed 32-bit int!

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. String filter | `O(d)` | `O(d)` |
| 2. Digit stack | `O(d)` | `O(d)` |
| 3. Place-value math | `O(d)` | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
