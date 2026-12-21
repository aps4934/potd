# 1833. Maximum Ice Cream Bars

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--21-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Maximum Ice Cream Bars](https://leetcode.com/problems/maximum-ice-cream-bars/)
- **Topics:** Array, Greedy, Sorting, Counting Sort
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/array/1833-maximum-ice-cream-bars/`](../../array/1833-maximum-ice-cream-bars/)
  - [`topics/greedy/1833-maximum-ice-cream-bars/`](../../greedy/1833-maximum-ice-cream-bars/)
  - [`topics/sorting/1833-maximum-ice-cream-bars/`](../../sorting/1833-maximum-ice-cream-bars/)
  - [`topics/counting-sort/1833-maximum-ice-cream-bars/`](../../counting-sort/1833-maximum-ice-cream-bars/)

<p align="center">
  <img src="assets/lc1833_3d.svg" alt="3D visual solution for #1833 Maximum Ice Cream Bars" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Always buy the cheapest ice cream bars first (greedy exchange argument). Counting sort achieves **`O(n + M)`**!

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

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
