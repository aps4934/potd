# 1833. Maximum Ice Cream Bars

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231833-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1833_3d.svg" alt="3D visual solution for #1833 Maximum Ice Cream Bars" width="100%" />
</p>

- **LeetCode Link:** [Maximum Ice Cream Bars](https://leetcode.com/problems/maximum-ice-cream-bars/)
- **Topics:** Array, Greedy, Sorting, Counting Sort
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> By the greedy exchange argument, replacing any expensive bar with an unbought cheaper bar never reduces the count.

### How the Optimal Approach Works
Count frequencies by price (`1..maxCost`) and buy as many of each price as `coins // price` allows — achieving `O(n + M)`!

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `maxIceCream_sort()`
- Approach 1: Greedy + Sort. Time O(n log n), Space O(n).

### Approach 2 — `maxIceCream_heap()`
- Approach 2: Min-heap greedy extraction. Time O(n + k log n), Space O(n).

### Approach 3 — `maxIceCream()` ⭐ Optimal
- Approach 3: Optimal counting-sort greedy. Time O(n + M), Space O(M).

---

## Pseudocode

```text
FUNCTION maxIceCream(costs, coins):
  Build frequency array cnt[1..maxCost]
  bought = 0
  FOR price FROM 1 TO maxCost:
    IF coins < price: BREAK
    take = MIN(cnt[price], coins DIV price)
    bought += take
    coins -= take * price
  RETURN bought
```

---

## Dry Run Example

> [!TIP]
> `costs=[1,3,2,4,1], coins=7` → buys `1, 1, 2, 3` (total `7`) → `4` bars.

---

## Edge Cases & Pitfalls

Not enough coins for even the cheapest bar → `0`.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Sort + greedy | `O(n log n)` | `O(n)` |
| 2. Min-heap greedy | `O(n + k log n)` | `O(n)` |
| 3. Counting-sort greedy | **`O(n + M)`** | `O(M)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
