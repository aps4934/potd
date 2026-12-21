# 3020. Find the Maximum Number of Elements in Subset

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%233020-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc3020_3d.svg" alt="3D visual solution for #3020 Find the Maximum Number of Elements in Subset" width="100%" />
</p>

- **LeetCode Link:** [Find the Maximum Number of Elements in Subset](https://leetcode.com/problems/find-the-maximum-number-of-elements-in-subset/)
- **Topics:** Array, Hash Table, Enumeration
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Every valid chain doubles exponents: `x → x² → x⁴ → ...`. Each non-peak value needs frequency `>= 2`; the peak only needs `>= 1`.

### How the Optimal Approach Works
Handle `x == 1` separately (all `1`s have same value, so take the largest **odd** count). For `x > 1`, walk `v = v * v` while `freq[v] >= 2`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `maximumLength_brute()`
- Approach 1: Check every distinct base without skipping. Time O(n log log M), Space O(n).

### Approach 2 — `maximumLength_memo()`
- Approach 2: Memoized chain depth from peaks downward. Time O(n), Space O(n).

### Approach 3 — `maximumLength()` ⭐ Optimal
- Approach 3: Optimal sorted-chain greedy skipping visited squares. Time O(n log n), Space O(n).

---

## Pseudocode

```text
FUNCTION maximumLength(nums):
  freq = Counter(nums)
  ans = freq[1] IF freq[1] odd ELSE MAX(0, freq[1] - 1)
  FOR x IN unique(nums) WHERE x != 1:
    cur = 0; v = x
    WHILE freq[v] >= 2:
      cur += 2; v = v * v
    IF freq[v] == 1: cur += 1
    ELSE: cur -= 1
    ans = MAX(ans, cur)
  RETURN ans
```

---

## Dry Run Example

> [!TIP]
> `[5,4,1,2,2]` → `[2, 4, 2]` gives length `3`.

---

## Edge Cases & Pitfalls

If a chain ends at `freq[v] == 0` (missing peak), subtract `1` to drop one copy of the previous value so the peak is odd!

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Direct chain enum | `O(n log log M)` | `O(n)` |
| 2. Memoized chains | `O(n)` | `O(n)` |
| 3. Sorted + seen skip | `O(n log n)` | `O(n)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
