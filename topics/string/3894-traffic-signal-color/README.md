# 3894. Traffic Signal Color

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--27-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Easy-10b981?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-Math-8b5cf6?style=for-the-badge" alt="Math" />
  <img src="https://img.shields.io/badge/Topic-String-0ea5e9?style=for-the-badge" alt="String" />
  <img src="https://img.shields.io/badge/Topic-Simulation-14b8a6?style=for-the-badge" alt="Simulation" />
</p>

<p align="center">
  <img src="assets/traffic_signal_hero_3d.jpg" alt="3D isometric illustration of Traffic Signal Color showing signal states and [0..1000] disjoint partition" width="100%" />
</p>

- **LeetCode Link:** [3894. Traffic Signal Color](https://leetcode.com/problems/traffic-signal-color/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + exhaustive `[0..1000]` test suite)
- **Daily Folder:** [`daily_problems/2026-12-27/`](../../../daily_problems/2026-12-27/)
- **Topic Folder(s):**
  - [`topics/math/3894-traffic-signal-color/`](../../math/3894-traffic-signal-color/)
  - [`topics/string/3894-traffic-signal-color/`](../../string/3894-traffic-signal-color/)
  - [`topics/simulation/3894-traffic-signal-color/`](../../simulation/3894-traffic-signal-color/)

---

## Problem Statement

You are given an integer `timer` representing the remaining time (in seconds) on a traffic signal.

The signal follows these rules:
- If `timer == 0`, the signal is `"Green"`.
- If `timer == 30`, the signal is `"Orange"`.
- If `30 < timer <= 90`, the signal is `"Red"`.

Return the current state of the signal. If none of the above conditions are met, return `"Invalid"`.

> [!NOTE]
> Notice the **intentional gaps** in the valid domain: `1 <= timer <= 29` and `timer > 90` do **not** map to any active light, so they must return `"Invalid"`. Only `62` integer values out of `[0, 1000]` (`0`, `30`, and `31..90`) produce a signal color!

### Examples

| # | `timer` | Condition Matched | Output |
| :-: | :-: | :--- | :-: |
| 1 | `60` | `30 < 60 <= 90` | `"Red"` |
| 2 | `5` | Not in `{0}`, `{30}`, or `(30, 90]` | `"Invalid"` |

**Constraints:** `0 <= timer <= 1000`

---

## Key Intuition: Disjoint Interval Partition

<p align="center">
  <img src="assets/signal_intervals_3d.svg" alt="3D isometric diagram of Traffic Signal Color disjoint partition across [0..1000]" width="100%" />
</p>

1. The valid domain splits `[0, 1000]` into five contiguous pieces:
   - `{0}` → `"Green"` (1 point)
   - `[1, 29]` → `"Invalid"` (29 points)
   - `{30}` → `"Orange"` (1 point)
   - `[31, 90]` → `"Red"` (60 points)
   - `[91, 1000]` → `"Invalid"` (910 points)
2. Because `{0}`, `{30}`, and `(30, 90]` are **pairwise disjoint**, checking them in any order is safe — at most one condition can ever be true.
3. Under integer arithmetic, the strict lower bound `30 < timer <= 90` is equivalent to the closed integer range `31 <= timer <= 90`.

> [!IMPORTANT]
> **Watch the boundary at `timer = 30`!** Because the Red rule is strictly `30 < timer <= 90` (not `30 <= timer <= 90`), `timer = 30` belongs exclusively to `"Orange"`, while `"Red"` starts at `31` and ends inclusively at `90`.

### Decision Flowchart

```mermaid
flowchart TD
    A["Input: timer (0 <= timer <= 1000)"] --> B{"timer == 0?"}
    B -- Yes --> G["Return &quot;Green&quot;"]
    B -- No --> C{"timer == 30?"}
    C -- Yes --> O["Return &quot;Orange&quot;"]
    C -- No --> D{"30 < timer <= 90?"}
    D -- Yes --> R["Return &quot;Red&quot;"]
    D -- No --> I["Return &quot;Invalid&quot;"]
```

---

## 3 Approaches Compared

<p align="center">
  <img src="assets/dispatch_comparison_3d.svg" alt="3D isometric comparison of State Table Simulation, Rule Table Scan, and O(1) Conditional Dispatch" width="100%" />
</p>

### Approach 1 · Brute Force (Finite-Domain State Table Simulation)
- Pre-populate an explicit per-second state array `states[0..max(90, timer)]` initialized to `"Invalid"`.
- Assign `states[0] = "Green"`, `states[30] = "Orange"`, and fill `states[31..90] = "Red"`, then return `states[timer]`.
- Directly mirrors simulating every second of the finite constraint domain `[0, 1000]`.

```python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer < 0:
            return "Invalid"
        limit = max(91, timer + 1)
        states = ["Invalid"] * limit
        states[0] = "Green"
        states[30] = "Orange"
        for t in range(31, 91):
            states[t] = "Red"
        return states[timer]
```

### Approach 2 · Better (Disjoint Interval Rule Table Scan)
- Store the signal specification declaratively as closed inclusive intervals `[(0, 0, "Green"), (30, 30, "Orange"), (31, 90, "Red")]`.
- Scan the `R = 3` rules in sequence and return the label of the first matching interval, falling back to `"Invalid"`.
- Eliminates the `O(U)` table allocation while remaining easy to extend if more timer states are added later.

```python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        rules = (
            (0, 0, "Green"),
            (30, 30, "Orange"),
            (31, 90, "Red"),
        )
        for low, high, color in rules:
            if low <= timer <= high:
                return color
        return "Invalid"
```

### Approach 3 · Optimal (Direct O(1) Conditional Branching) ⭐ Optimal
- Evaluate the three disjoint conditions directly with guarded `if` statements and return `"Invalid"` as the fallthrough.
- Executes at most 3 integer comparisons in `O(1)` time with zero heap allocations (`O(1)` space).

```python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"
```

> [!TIP]
> In Python, chained comparisons like `30 < timer <= 90` evaluate `timer` only once (`30 < timer and timer <= 90`), keeping the branch both concise and idiomatic.

---

## Visual Dry Run (`timer = 60` and `timer = 5`)

```mermaid
flowchart LR
    T60["timer = 60"] --> C1["60 == 0? No"] --> C2["60 == 30? No"] --> C3["30 < 60 <= 90? Yes"] --> Out1["&quot;Red&quot;"]
    T5["timer = 5"] --> D1["5 == 0? No"] --> D2["5 == 30? No"] --> D3["30 < 5 <= 90? No"] --> Out2["&quot;Invalid&quot;"]
```

| Test Case | `timer` | `timer == 0` | `timer == 30` | `30 < timer <= 90` | Returned Output |
| :---: | :-: | :-: | :-: | :-: | :-: |
| Example 1 | `60` | `False` | `False` | **`True`** | **`"Red"`** |
| Example 2 | `5` | `False` | `False` | `False` | **`"Invalid"`** |
| Boundary | `0` | **`True`** | — | — | **`"Green"`** |
| Boundary | `30` | `False` | **`True`** | — | **`"Orange"`** |
| Boundary | `31` | `False` | `False` | **`True`** | **`"Red"`** |
| Boundary | `90` | `False` | `False` | **`True`** | **`"Red"`** |
| Boundary | `91` | `False` | `False` | `False` | **`"Invalid"`** |

---

<details>
<summary><b>Edge Cases &amp; Partition Completeness Proof (click to expand)</b></summary>

1. **Lower bound (`timer = 0`):** Returns `"Green"` immediately.
2. **Gap `[1, 29]` (`timer = 1, 5, 29`):** Fails `== 0`, `== 30`, and `30 < timer <= 90`, so returns `"Invalid"`.
3. **Exact transition point (`timer = 30`):** Matches `timer == 30` → `"Orange"`. Even if `30 < timer <= 90` were checked first, `30 < 30` is `False`, proving the regions do not overlap.
4. **Upper edge of Red (`timer = 90` vs `timer = 91`):** `90 <= 90` is `True` (`"Red"`), while `91 <= 90` is `False` (`"Invalid"`).
5. **Disjointness proof:** Let $A = \{0\}$, $B = \{30\}$, $C = \{t \in \mathbb{Z} \mid 31 \le t \le 90\}$. Clearly $A \cap B = \emptyset$, $B \cap C = \emptyset$, and $A \cap C = \emptyset$. Therefore $f(t)$ is well-defined on $\mathbb{Z}$ with $D = \mathbb{Z} \setminus (A \cup B \cup C)$ mapping unambiguously to `"Invalid"`.

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Finite-Domain State Table | `O(U)` | `O(U)` | Simulation | `U = max(91, timer + 1) <= 1001` |
| 2. Disjoint Interval Rule Scan | `O(R)` (`O(1)`) | `O(R)` (`O(1)`) | Table-Driven | `R = 3` extensible `(low, high, label)` rules |
| 3. **Direct Conditional Branching** ⭐ | **`O(1)`** | **`O(1)`** | Math / Control Flow | At most 3 comparisons, zero allocations |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 10 common tests (3 approaches) and 1001 exhaustive domain tests [0..1000] passed!
```
