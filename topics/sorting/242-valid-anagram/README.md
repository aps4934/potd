# 242. Valid Anagram

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%23242-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc242_3d.svg" alt="3D visual solution for #242 Valid Anagram" width="100%" />
</p>

- **LeetCode Link:** [Valid Anagram](https://leetcode.com/problems/valid-anagram/)
- **Topics:** Hash Table, String, Sorting
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Anagrams have identical multisets of characters — decrementing for `t` cancels out incrementing for `s`.

### How the Optimal Approach Works
If lengths differ, return `False` immediately. Use a 26-int delta array over `'a'..'z'` and assert all zeros at the end.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `isAnagram_sort()`
- Approach 1: Sort both strings. Time O(n log n), Space O(n).

### Approach 2 — `isAnagram_counter()`
- Approach 2: Hash map Counter compare. Time O(n), Space O(Σ).

### Approach 3 — `isAnagram()` ⭐ Optimal
- Approach 3: Fixed 26-bucket delta array. Time O(n), Space O(1).

---

## Pseudocode

```text
IF len(s) != len(t): RETURN FALSE
cnt[26] = 0
FOR i = 0..len(s)-1: cnt[s[i]-'a']++; cnt[t[i]-'a']--
RETURN all(c == 0 for c in cnt)
```

---

## Dry Run Example

> [!TIP]
> `"anagram"` vs `"nagaram"` → every bucket returns to `0` → `True`.

---

## Edge Cases & Pitfalls

Different lengths; repeated characters with mismatched counts.

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Sort compare | `O(n log n)` | `O(n)` |
| 2. Counter map | `O(n)` | `O(Σ)` |
| 3. 26-bucket array | **`O(n)`** | **`O(1)`** |

---

## Run Tests Locally

```bash
python3 solution.py
```
