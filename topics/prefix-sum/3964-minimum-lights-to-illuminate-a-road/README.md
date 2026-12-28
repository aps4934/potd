# 3964. Minimum Lights to Illuminate a Road

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--28-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-Array-8b5cf6?style=for-the-badge" alt="Array" />
  <img src="https://img.shields.io/badge/Topic-Prefix_Sum-0ea5e9?style=for-the-badge" alt="Prefix Sum" />
</p>

<p align="center">
  <img src="assets/road_illumination_hero_3d.jpg" alt="3D isometric illustration of Minimum Lights to Illuminate a Road showing existing cyan lamp at index 3 and new amber bulb at index 1" width="100%" />
</p>

- **LeetCode Link:** [3964. Minimum Lights to Illuminate a Road](https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + 352 test cases + `n = 100,000` stress test)
- **Daily Folder:** [`daily_problems/2026-12-28/`](../../../daily_problems/2026-12-28/)
- **Topic Folder(s):**
  - [`topics/array/3964-minimum-lights-to-illuminate-a-road/`](../../array/3964-minimum-lights-to-illuminate-a-road/)
  - [`topics/prefix-sum/3964-minimum-lights-to-illuminate-a-road/`](../../prefix-sum/3964-minimum-lights-to-illuminate-a-road/)

---

## Problem Statement

You are given an integer array `lights` of length `n`, representing positions `0` through `n - 1` on a road.

For each position `i`:
- If `lights[i] = v` where `v > 0`, there is a working bulb at position `i` that **illuminates** every position from `max(0, i - v)` to `min(n - 1, i + v)`, inclusive.
- If `lights[i] = 0`, there is no working bulb at position `i`.

A position is **visible** if it is illuminated by **at least** one working bulb.

You may install **additional** bulbs at **any** positions. Each additional bulb installed at position `j` illuminates positions from `max(0, j - 1)` to `min(n - 1, j + 1)`, inclusive.

Return the minimum number of additional bulbs required to make **every** position on the road visible.

> [!NOTE]
> An additional bulb placed at `j` has a **fixed radius of 1**, illuminating the 3-cell window `[j - 1, j, j + 1]` (clamped to `[0, n - 1]`). Existing working bulbs, by contrast, can have arbitrary radius `v <= n`.

### Examples

| # | `lights` | Existing Coverage | Additional Bulb Placement(s) | Output |
| :-: | :--- | :--- | :--- | :-: |
| 1 | `[0, 0, 0, 0]` | None | `j = 1` covers `[0, 1, 2]`, `j = 3` covers `[2, 3]` | `2` |
| 2 | `[0, 0, 0, 2, 0]` | `[1, 2, 3, 4]` from `i = 3` | `j = 1` covers `[0, 1, 2]` | `1` |

**Constraints:** `1 <= n == lights.length <= 10^5`, `0 <= lights[i] <= n`

---

## Key Intuition: Difference Array + Greedy Radius-1 Placement

<p align="center">
  <img src="assets/road_illumination_3d.svg" alt="3D isometric diagram of Difference Array marking and Greedy Radius-1 placement on Example 2" width="100%" />
</p>

1. **Decouple existing coverage from new placements:** Any working bulb at `i` with `v > 0` illuminates `[L, R] = [max(0, i - v), min(n - 1, i + v)]`. Because `v` can be as large as `n`, marking each cell in a loop takes `O(n^2)` worst-case time. Using a **difference array** `diff[0..n]` reduces each interval update to `O(1)`: `diff[L] += 1` and `diff[R + 1] -= 1`.
2. **Greedy left-to-right sweep:** Sweep `i` from `0` to `n - 1` while accumulating `active += diff[i]`. Whenever we hit the **first** dark position `i` (`active == 0` and not covered by an earlier new bulb):
   - Any new bulb covering `i` must be placed at `j in {i - 1, i, i + 1}`.
   - Placing it as **far right as possible** at `j = min(n - 1, i + 1)` still covers `i` and maximizes future coverage up to `i + 2`.
   - Therefore, we increment `added += 1` and set `covered_until = i + 2`.

> [!IMPORTANT]
> When jumping past `[i, i + 1, i + 2]` in the optimal single-sweep approach, **never skip updating `active += diff[k]`** for `k = i + 1` and `k = i + 2`! Using `covered_until = i + 2` while letting the `for i in range(n)` loop advance one index at a time keeps `active` synchronized at every position.

### Algorithm Flowchart

```mermaid
flowchart TD
    A["Initialize diff[0..n] = 0"] --> B["For each (i, v) with v > 0"]
    B --> C["diff[max(0, i - v)] += 1; diff[min(n - 1, i + v) + 1] -= 1"]
    C --> D["Set added = 0, active = 0, covered_until = -1"]
    D --> E["For i = 0 .. n - 1: active += diff[i]"]
    E --> F{"active == 0 and i > covered_until?"}
    F -- Yes --> G["Install at min(n - 1, i + 1): added += 1, covered_until = i + 2"]
    F -- No --> H["Position i already visible"]
    G --> I{"More positions?"}
    H --> I
    I -- Yes --> E
    I -- No --> J["Return added"]
```

---

## 3 Approaches Compared

<p align="center">
  <img src="assets/approach_comparison_3d.svg" alt="3D isometric comparison of Direct Range Marking, Interval Sorting, and Difference Array + Prefix Sweep" width="100%" />
</p>

### Approach 1 · Brute Force (Direct Range Marking + Greedy Jump)
- Allocate `visible = [False] * n`. For each `i` with `v = lights[i] > 0`, loop `k` over `[max(0, i - v), min(n - 1, i + v)]` and set `visible[k] = True`.
- Walk `i` from `0` to `n - 1`; if `not visible[i]`, increment `added` and jump `i += 3`, otherwise `i += 1`.
- Simple baseline, but takes `O(n^2)` time when many bulbs have large `v`.

```python
class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        visible = [False] * n
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                for k in range(left, right + 1):
                    visible[k] = True

        added = 0
        i = 0
        while i < n:
            if not visible[i]:
                added += 1
                i += 3
            else:
                i += 1
        return added
```

### Approach 2 · Better (Interval Sorting, Merging & Dark-Gap Formula)
- Convert every working bulb into an interval `(max(0, i - v), min(n - 1, i + v))` and sort them.
- Track the rightmost covered index `covered_end`. Whenever `left > covered_end + 1`, the gap length is `gap_len = left - (covered_end + 1)` and requires `ceil(gap_len / 3) = (gap_len + 2) // 3` additional bulbs.
- Handle any trailing dark gap after the last interval using `(n - 1 - covered_end + 2) // 3`.

```python
class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        intervals = []
        for i, v in enumerate(lights):
            if v > 0:
                intervals.append((max(0, i - v), min(n - 1, i + v)))

        if not intervals:
            return (n + 2) // 3

        intervals.sort()
        added = 0
        covered_end = -1

        for left, right in intervals:
            if left > covered_end + 1:
                gap_len = left - (covered_end + 1)
                added += (gap_len + 2) // 3
            if right > covered_end:
                covered_end = right

        if covered_end < n - 1:
            tail_gap = (n - 1) - covered_end
            added += (tail_gap + 2) // 3

        return added
```

### Approach 3 · Optimal (Difference Array + Prefix-Sum Sweep) ⭐ Optimal
- Record each bulb's `[L, R]` span in `diff` in `O(1)` time (`diff[L] += 1`, `diff[R + 1] -= 1`).
- Perform one linear prefix-sum pass over `0..n-1` tracking `active += diff[i]` and `covered_until`.
- Achieves strict `O(n)` time and `O(n)` space with zero sorting overhead.

```python
class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        added = 0
        active = 0
        covered_until = -1
        for i in range(n):
            active += diff[i]
            if active == 0 and i > covered_until:
                added += 1
                covered_until = i + 2

        return added
```

> [!TIP]
> Notice why Approach 2 (`ceil(gap / 3)`) and Approach 3 (`covered_until = i + 2`) always agree: any working bulb has `v >= 1`, so any interior visible block has length at least `2v + 1 >= 3`. Since an additional bulb spans at most 3 cells (`[j - 1, j + 1]`), it can **never** bridge two separate dark gaps across an interior visible block!

---

## Visual Dry Run (`lights = [0, 0, 0, 2, 0]`)

```mermaid
flowchart LR
    S0["Build diff: diff[1]=+1, diff[5]=-1"] --> S1["i=0: active=0, i > -1 => add @1, until=2"]
    S1 --> S2["i=1: active=1 (visible)"]
    S2 --> S3["i=2: active=1 (visible)"]
    S3 --> S4["i=3: active=1 (visible)"]
    S4 --> S5["i=4: active=1 => Return 1"]
```

| `i` | `diff[i]` | `active` | `i > covered_until`? | Action | `covered_until` | `added` |
| :-: | :-: | :-: | :-: | :--- | :-: | :-: |
| `0` | `0` | `0` | `0 > -1` (**True**) | Install new bulb at `min(4, 1) = 1` | `2` | `1` |
| `1` | `+1` | `1` | — (`active > 0`) | Already illuminated | `2` | `1` |
| `2` | `0` | `1` | — (`active > 0`) | Already illuminated | `2` | `1` |
| `3` | `0` | `1` | — (`active > 0`) | Already illuminated | `2` | `1` |
| `4` | `0` | `1` | — (`active > 0`) | Already illuminated | `2` | `1` |

---

<details>
<summary><b>Edge Cases &amp; Greedy Exchange Proof (click to expand)</b></summary>

1. **Single dark cell (`lights = [0]`):** `i = 0` triggers `added = 1`, `covered_until = 2`, loop ends, returns `1`.
2. **Dark cell at the end (`lights = [1, 0, 0, 0]`):** Working bulb at `0` covers `[0, 1]`. First dark cell is `i = 2`; installing at `min(3, 3) = 3` covers `[2, 3]` and returns `1`.
3. **Only the last position is dark (`i = n - 1`):** Installing at `min(n - 1, i + 1) = n - 1` covers `[n - 2, n - 1]` (or `[0]` when `n = 1`), cleanly illuminating `n - 1` without out-of-bounds access.
4. **Greedy Exchange Argument:** Let `i` be the leftmost uncovered position. Any valid solution must place some additional bulb at `j <= i + 1` to cover `i`. Shifting that bulb rightward to `j' = min(n - 1, i + 1)` still covers `i` (since `j' - 1 <= i`) and covers a superset of positions `>= i` compared to any `j <= j'`. By induction on the remaining uncovered suffix `[i + 3, n - 1]`, the greedy choice is optimal.

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Direct Range Marking | `O(n^2)` | `O(n)` | Brute Force Simulation | Loops `[L..R]` for every working bulb |
| 2. Interval Sort + Gap Ceil | `O(n log n)` | `O(n)` | Sorting / Interval Merge | Sums `(gap_len + 2) // 3` over dark gaps |
| 3. **Difference Array + Prefix Sweep** ⭐ | **`O(n)`** | **`O(n)`** | Difference Array / Greedy | Two linear passes; scales cleanly to `n = 10^5` |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 12 common tests (3 approaches), 340 differential tests, and n=100,000 stress test passed!
```
