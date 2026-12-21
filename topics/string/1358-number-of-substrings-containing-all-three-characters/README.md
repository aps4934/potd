# 1358. Number of Substrings Containing All Three Characters

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231358-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1358_3d.svg" alt="3D visual solution for #1358 Number of Substrings Containing All Three Characters" width="100%" />
</p>

- **LeetCode Link:** [Number of Substrings Containing All Three Characters](https://leetcode.com/problems/number-of-substrings-containing-all-three-characters/)
- **Topics:** Hash Table, String, Sliding Window
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> At right index `i`, EVERY starting index `0..min(last[a], last[b], last[c])` forms a valid substring ending at `i`.

### How the Optimal Approach Works
Update `last[ch] = i` and immediately add `1 + min(last)` — if any letter is still `-1`, `1 + (-1) = 0` contributes nothing!

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `numberOfSubstrings_brute()`
- Approach 1: Brute force. Time O(n^2), Space O(1).

### Approach 2 — `numberOfSubstrings_window()`
- Approach 2: Sliding window [l..r]. Time O(n), Space O(1).

### Approach 3 — `numberOfSubstrings()` ⭐ Optimal
- Approach 3: Optimal last-seen index tracker. Time O(n), Space O(1).

---

## Pseudocode

```text
FUNCTION numberOfSubstrings(s):
  last = [-1, -1, -1]; ans = 0
  FOR i FROM 0 TO len(s) - 1:
    last[s[i] - 'a'] = i
    ans = ans + (1 + MIN(last[0], last[1], last[2]))
  RETURN ans
```

---

## Dry Run Example

> [!TIP]
> `"aaacb"` → at `i=4 ('b')`, `last=[2,4,3]`, adds `1+2 = 3` → total `3`.

---

## Edge Cases & Pitfalls

Strings missing any of `'a','b','c'` return `0` automatically.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute force w/ bitmask | `O(n^2)` | `O(1)` |
| 2. Sliding window | `O(n)` | `O(1)` |
| 3. Last-seen index | `O(n)` | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
