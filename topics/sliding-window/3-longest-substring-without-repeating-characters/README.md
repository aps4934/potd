# 3. Longest Substring Without Repeating Characters

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%233-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc3_3d.svg" alt="3D visual solution for #3 Longest Substring Without Repeating Characters" width="100%" />
</p>

- **LeetCode Link:** [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- **Topics:** Hash Table, String, Sliding Window
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Every character only enters the window once — jump `l` past the previous repeat instead of restarting.

### How the Optimal Approach Works
Maintain `last[ch] = most recent index`. Whenever `ch` reappears at `r` with `last[ch] >= l`, leap `l = last[ch] + 1`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `lengthOfLongestSubstring_brute()`
- Approach 1: Brute force. Time O(n^2), Space O(min(n, Σ)).

### Approach 2 — `lengthOfLongestSubstring_set()`
- Approach 2: Sliding window with set shrink. Time O(n), Space O(min(n, Σ)).

### Approach 3 — `lengthOfLongestSubstring()` ⭐ Optimal
- Approach 3: Optimal last-seen index jump. Time O(n), Space O(min(n, Σ)).

---

## Pseudocode

```text
last = map(); l = 0; best = 0
FOR r, ch IN enumerate(s):
  IF ch IN last AND last[ch] >= l: l = last[ch] + 1
  last[ch] = r
  best = MAX(best, r - l + 1)
RETURN best
```

---

## Dry Run Example

> [!TIP]
> s = `"abcabcbb"` → `[a,b,c]` gives 3; next `a` leaps `l` to 1; best stays `3`.

---

## Edge Cases & Pitfalls

Empty string `""` → `0`; all identical `"bbbbb"` → `1`; never move `l` backwards (`last[ch] >= l`!).

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Brute Force | `O(n^2)` | `O(Σ)` |
| 2. Window + Set | `O(n)` | `O(Σ)` |
| 3. Last-seen jump | **`O(n)`** | `O(Σ)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
