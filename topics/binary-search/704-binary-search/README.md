# 704. Binary Search

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%23704-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc704_3d.svg" alt="3D visual solution for #704 Binary Search" width="100%" />
</p>

- **LeetCode Link:** [Binary Search](https://leetcode.com/problems/binary-search/)
- **Topics:** Array, Binary Search
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Overflow-safe `mid = lo + (hi - lo) // 2` halves the sorted search space every iteration.

### How the Optimal Approach Works
Compare `nums[mid]` vs `target` and discard the impossible half strictly (`lo = mid + 1` or `hi = mid - 1`).

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `search_recursive()`
- Approach 1: Recursive binary search. Time O(log n), Space O(log n).

### Approach 2 — `search_bisect()`
- Approach 2: Standard library bisect_left. Time O(log n), Space O(1).

### Approach 3 — `search()` ⭐ Optimal
- Approach 3: Iterative overflow-safe binary search. Time O(log n), Space O(1).

---

## Pseudocode

```text
lo = 0; hi = n - 1
WHILE lo <= hi:
  mid = lo + (hi - lo) / 2
  IF nums[mid] == target: RETURN mid
  IF nums[mid] < target: lo = mid + 1 ELSE: hi = mid - 1
RETURN -1
```

---

## Dry Run Example

> [!TIP]
> `[-1,0,3,5,9,12], target=9` → `mid=2 (3)` → go right → `mid=4 (9)` → return `4`.

---

## Edge Cases & Pitfalls

Target absent → `-1`; single-element array; closed interval requires `while lo <= hi`.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Recursive | `O(log n)` | `O(log n)` |
| 2. bisect_left | `O(log n)` | `O(1)` |
| 3. Iterative | **`O(log n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
