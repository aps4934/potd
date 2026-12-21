# 1189. Maximum Number of Balloons

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231189-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1189_3d.svg" alt="3D visual solution for #1189 Maximum Number of Balloons" width="100%" />
</p>

- **LeetCode Link:** [Maximum Number of Balloons](https://leetcode.com/problems/maximum-number-of-balloons/)
- **Topics:** Hash Table, String, Counting
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Each `'balloon'` needs 1 `b`, 1 `a`, **2 `l`s**, **2 `o`s**, and 1 `n` — the scarcest letter bottlenecks the total.

### How the Optimal Approach Works
Count the 5 letters in one pass, then return `min(b, a, l // 2, o // 2, n)`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `maxNumberOfBalloons_sim()`
- Approach 1: Repeatedly consume 'balloon'. Time O(n), Space O(1).

### Approach 2 — `maxNumberOfBalloons_counter()`
- Approach 2: Counter bottleneck ratio. Time O(n), Space O(1).

### Approach 3 — `maxNumberOfBalloons()` ⭐ Optimal
- Approach 3: Direct 5-bucket formula. Time O(n), Space O(1).

---

## Pseudocode

```text
FUNCTION maxNumberOfBalloons(text):
  Count occurrences of each char in text
  RETURN MIN(cnt['b'], cnt['a'], cnt['l'] DIV 2, cnt['o'] DIV 2, cnt['n'])
```

---

## Dry Run Example

> [!TIP]
> `"loonbalxballpoon"` → `b:2, a:2, l:4, o:4, n:2` → `min(2,2,2,2,2) = 2`.

---

## Edge Cases & Pitfalls

Missing any required letter → `0`; integer division `// 2` for `l` and `o`!

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Simulation | `O(n)` | `O(1)` |
| 2. Counter ratio | `O(n)` | `O(1)` |
| 3. 5-variable scan | `O(n)` | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
