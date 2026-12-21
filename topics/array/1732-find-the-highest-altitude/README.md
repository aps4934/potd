# 1732. Find the Highest Altitude

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231732-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1732_3d.svg" alt="3D visual solution for #1732 Find the Highest Altitude" width="100%" />
</p>

- **LeetCode Link:** [Find the Highest Altitude](https://leetcode.com/problems/find-the-highest-altitude/)
- **Topics:** Array, Prefix Sum
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Altitude after step `i` is simply the prefix sum of `gain[0..i]` starting from `0`.

### How the Optimal Approach Works
Accumulate `alt += g` and update `best = max(best, alt)` in one `O(1)`-space pass.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `largestAltitude_array()`
- Approach 1: Full prefix sum array. Time O(n), Space O(n).

### Approach 2 — `largestAltitude_accumulate()`
- Approach 2: itertools.accumulate generator. Time O(n), Space O(1).

### Approach 3 — `largestAltitude()` ⭐ Optimal
- Approach 3: Optimal O(1) space running sum. Time O(n), Space O(1).

---

## Pseudocode

```text
FUNCTION largestAltitude(gain):
  alt = 0; best = 0
  FOR g IN gain:
    alt = alt + g
    best = MAX(best, alt)
  RETURN best
```

---

## Dry Run Example

> [!TIP]
> `[-5,1,5,0,-7]` → altitudes `[0,-5,-4,1,1,-6]` → max is `1`.

---

## Edge Cases & Pitfalls

All negative gains still start at altitude `0`, so return `0` (not negative)!

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Prefix array | `O(n)` | `O(n)` |
| 2. Generator accumulate | `O(n)` | `O(1)` |
| 3. Running max sum | `O(n)` | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
