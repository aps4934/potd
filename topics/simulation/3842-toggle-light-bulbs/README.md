# 3842. Toggle Light Bulbs

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--26-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-Array-8b5cf6?style=for-the-badge" alt="Array" />
  <img src="https://img.shields.io/badge/Topic-Hash_Table-0ea5e9?style=for-the-badge" alt="Hash Table" />
  <img src="https://img.shields.io/badge/Topic-Sorting-ec4899?style=for-the-badge" alt="Sorting" />
  <img src="https://img.shields.io/badge/Topic-Simulation-14b8a6?style=for-the-badge" alt="Simulation" />
</p>

<p align="center">
  <img src="assets/toggle_parity_3d.svg" alt="3D isometric diagram of Toggle Light Bulbs showing toggle stream parity and ordered boolean sweep" width="100%" />
</p>

- **LeetCode Link:** [3842. Toggle Light Bulbs](https://leetcode.com/problems/toggle-light-bulbs/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + runnable test suite)
- **Daily Folder:** [`daily_problems/2026-12-26/`](../../../daily_problems/2026-12-26/)
- **Topic Folder(s):**
  - [`topics/array/3842-toggle-light-bulbs/`](../../array/3842-toggle-light-bulbs/)
  - [`topics/hash-table/3842-toggle-light-bulbs/`](../../hash-table/3842-toggle-light-bulbs/)
  - [`topics/sorting/3842-toggle-light-bulbs/`](../../sorting/3842-toggle-light-bulbs/)
  - [`topics/simulation/3842-toggle-light-bulbs/`](../../simulation/3842-toggle-light-bulbs/)

---

## Problem Statement

You are given an array `bulbs` of integers between `1` and `100`.

There are `100` light bulbs numbered from `1` to `100`, all initially **switched off**. For each element `bulbs[i]`:
- If the `bulbs[i]`-th light bulb is currently **off**, switch it **on**.
- Otherwise, switch it **off**.

Return the list of integers denoting the light bulbs that are **on** at the end, **sorted in ascending order**. If no bulb is on, return `[]`.

> [!NOTE]
> Every toggle is a modulo-2 flip (`state[b] ^= 1`). Because XOR / flipping is **commutative and associative**, the order in which `bulbs[i]` appears does not change the final bulb states — only the **parity** (odd vs. even count) of each label matters!

### Examples

| # | `bulbs` | Step-by-Step Bulb States | Output |
| :-: | :--- | :--- | :-: |
| 1 | `[10, 30, 20, 10]` | `10` ON → `30` ON → `20` ON → `10` OFF | `[20, 30]` |
| 2 | `[100, 100]` | `100` ON → `100` OFF | `[]` |

**Constraints:** `1 <= bulbs.length <= 100` · `1 <= bulbs[i] <= 100`

---

## Key Intuition: Parity Flipping & Free Ascending Order

1. A bulb starts `OFF (0)`. Each occurrence flips `0 <-> 1`.
2. After `k` occurrences:
   - `k` is **odd** (`k % 2 == 1`) → bulb finishes **ON**.
   - `k` is **even** (`k % 2 == 0`) → bulb finishes **OFF**.
3. Since all labels lie in `[1, 100]`, storing states in a boolean array `is_on[1..max(bulbs)]` lets us sweep indices from `1` to `max(bulbs)` and collect active bulbs **already in sorted order** without calling a sort!

> [!IMPORTANT]
> **Why `O(n + M)` beats `O(n log n)` here:** With `M = max(bulbs) <= 100`, a boolean array acts as a parity-only counting sort. Toggling takes `O(1)` per element, and sweeping `1..M` visits keys in strictly increasing order in `O(M)` time.

### Decision Flowchart

```mermaid
flowchart TD
    A["Input: bulbs array (1 <= bulbs[i] <= 100)"] --> B{"Need O(n) optimal\nwith bounded domain?"}
    B -- Yes --> C["Allocate is_on[0..max(bulbs)] = False"]
    C --> D["For b in bulbs:\nflip is_on[b] = not is_on[b]"]
    D --> E["Sweep b = 1..max(bulbs)\ncollect if is_on[b]"]
    B -- "Unbounded IDs" --> F["Sort bulbs in O(n log n)"]
    F --> G["Group consecutive runs;\nemit if run_length % 2 == 1"]
```

---

## 3 Approaches Compared

### Approach 1 · Brute Force (Direct Active-List Simulation)
- Maintain a dynamic list `active` of currently ON bulbs, mirroring the problem statement literally.
- For each `b` in `bulbs`: linearly search `active`; if found, `remove(b)`, else `append(b)`.
- Sort `active` in ascending order at the end.

```python
class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        active = []
        for b in bulbs:
            if b in active:
                active.remove(b)
            else:
                active.append(b)
        active.sort()
        return active
```

### Approach 2 · Better (Sorting + Consecutive Run-Length Parity Scan)
- Sort a copy `ordered = sorted(bulbs)` so identical bulb IDs become adjacent in ascending order.
- Walk maximal runs `ordered[i..j-1]`; whenever `(j - i) % 2 == 1`, append `ordered[i]`.
- Produces sorted output directly and works even if bulb labels were arbitrary integers (`10^9`).

```python
class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        ordered = sorted(bulbs)
        res = []
        n = len(ordered)
        i = 0
        while i < n:
            j = i + 1
            while j < n and ordered[j] == ordered[i]:
                j += 1
            if (j - i) % 2 == 1:
                res.append(ordered[i])
            i = j
        return res
```

### Approach 3 · Optimal (Fixed-Domain Boolean Toggle Array + Ascending Sweep) ⭐ Optimal
- Allocate `is_on = [False] * (max(bulbs) + 1)` (at most `101` booleans).
- Flip `is_on[b] = not is_on[b]` for every `b` in `bulbs`.
- Sweep `1..max(bulbs)` in ascending order and return all indices where `is_on[b]` is `True`.

```python
class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        if not bulbs:
            return []
        max_bulb = max(bulbs)
        is_on = [False] * (max_bulb + 1)
        for b in bulbs:
            is_on[b] = not is_on[b]
        return [b for b in range(1, max_bulb + 1) if is_on[b]]
```

> [!TIP]
> A **Hash Set** (`seen ^= {b}` or `if b in seen: seen.remove(b) else: seen.add(b)`, then `sorted(seen)`) is another clean `O(n + k log k)` option when `bulbs[i]` can be huge and sparse, where `k` is the number of bulbs ending ON.

---

## Visual Dry Run (`bulbs = [10, 30, 20, 10]`)

<p align="center">
  <img src="assets/counting_sweep_3d.svg" alt="3D isometric comparison of Sorting Run-Length Parity vs Domain Toggle Array Sweep" width="100%" />
</p>

```mermaid
flowchart LR
    S0["Init\nis_on[*] = False"] --> S1["i=0: b=10\nis_on[10] = True"]
    S1 --> S2["i=1: b=30\nis_on[30] = True"]
    S2 --> S3["i=2: b=20\nis_on[20] = True"]
    S3 --> S4["i=3: b=10\nis_on[10] = False"]
    S4 --> S5["Sweep 1..30\nOutput: [20, 30]"]
```

| Step | `bulbs[i]` | Action | Active State Snapshot |
| :-: | :-: | :--- | :--- |
| Init | — | All bulbs OFF | `{}` |
| `0` | `10` | `is_on[10]: False -> True` | `{10}` |
| `1` | `30` | `is_on[30]: False -> True` | `{10, 30}` |
| `2` | `20` | `is_on[20]: False -> True` | `{10, 20, 30}` |
| `3` | `10` | `is_on[10]: True -> False` | `{20, 30}` |
| Sweep | `1..30` | Collect `True` indices in order | **`[20, 30]`** |

---

<details>
<summary><b>Edge Cases &amp; Parity Correctness Proof (click to expand)</b></summary>

1. **All bulbs cancel out (`[100, 100]` or `[42, 42, 42, 42]`):** Every label appears an even number of times, so every `is_on[b]` returns to `False`, and the ascending sweep returns `[]`.
2. **Single bulb (`[1]`):** One toggle leaves `is_on[1] = True` → `[1]`.
3. **Odd frequency > 1 (`[5, 5, 5]`):** Three flips (`False -> True -> False -> True`) leave bulb `5` ON → `[5]`.
4. **Why parity suffices (proof):** Let $c_x$ be the multiplicity of bulb label $x$ in `bulbs`. Because toggling bulb $x$ maps state $s \in \{0, 1\}$ to $s \oplus 1$ and XOR is commutative, the final state of bulb $x$ is $0 \oplus \underbrace{1 \oplus \dots \oplus 1}_{c_x\text{ times}} = c_x \bmod 2$. Thus bulb $x$ is ON iff $c_x$ is odd.

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Direct Active-List Simulation | `O(n^2)` | `O(n)` | Simulation | Linear scan + `remove()` per toggle |
| 2. Sort + Run-Length Parity Scan | `O(n log n)` | `O(n)` | Sorting | No domain bound required |
| 3. **Boolean Toggle Array + Sweep** ⭐ | **`O(n + M)`** | **`O(M)`** | Array / Counting | `M = max(bulbs) <= 100` → `O(n)` time, `O(1)` aux space |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 10 common tests (3 approaches) and 60 differential tests passed!
```
