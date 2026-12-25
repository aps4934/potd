# 672. Bulb Switcher II

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--25-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-Math-8b5cf6?style=for-the-badge" alt="Math" />
  <img src="https://img.shields.io/badge/Topic-Bit_Manipulation-0ea5e9?style=for-the-badge" alt="Bit Manipulation" />
  <img src="https://img.shields.io/badge/Topic-Depth--First_Search-ec4899?style=for-the-badge" alt="Depth-First Search" />
  <img src="https://img.shields.io/badge/Topic-Breadth--First_Search-14b8a6?style=for-the-badge" alt="Breadth-First Search" />
</p>

<p align="center">
  <img src="assets/bulb_switcher_3d.jpg" alt="3D isometric illustration of Bulb Switcher II showing 4 toggle switches, 3 independent basis bulbs, and period-6 symmetry" width="100%" />
</p>

- **LeetCode Link:** [672. Bulb Switcher II](https://leetcode.com/problems/bulb-switcher-ii/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + runnable test suite)
- **Daily Folder:** [`daily_problems/2026-12-25/`](../../../daily_problems/2026-12-25/)
- **Topic Folder(s):**
  - [`topics/math/672-bulb-switcher-ii/`](../../math/672-bulb-switcher-ii/)
  - [`topics/bit-manipulation/672-bulb-switcher-ii/`](../../bit-manipulation/672-bulb-switcher-ii/)
  - [`topics/depth-first-search/672-bulb-switcher-ii/`](../../depth-first-search/672-bulb-switcher-ii/)
  - [`topics/breadth-first-search/672-bulb-switcher-ii/`](../../breadth-first-search/672-bulb-switcher-ii/)

---

## Problem Statement

There is a room with `n` bulbs labeled from `1` to `n` that all start **turned ON**, and **four buttons** on the wall:

- **Button 1:** Flips all bulbs (`1, 2, 3, ...`).
- **Button 2:** Flips even-labeled bulbs (`2, 4, 6, ...`).
- **Button 3:** Flips odd-labeled bulbs (`1, 3, 5, ...`).
- **Button 4:** Flips bulbs with label `j = 3k + 1` (`1, 4, 7, 10, ...`).

You must perform **exactly** `presses` button presses in total (you may pick any button on each press, including repeating buttons). Return the number of **different possible bulb statuses** after performing all `presses` presses.

> [!NOTE]
> Even though `n <= 1000` and `presses <= 1000`, the search space does **not** grow with `n` or `presses`: button toggles commute over $\mathbb{F}_2$, pressing any button twice cancels out ($B_i^2 = I$), and every bulb repeats its dependence every `lcm(1, 2, 3) = 6` positions.

### Examples

| # | `n` | `presses` | Reachable Statuses | Output |
| :-: | :-: | :-: | :--- | :-: |
| 1 | `1` | `1` | `[off]` (B1), `[on]` (B2) | `2` |
| 2 | `2` | `1` | `[off, off]` (B1), `[on, off]` (B2), `[off, on]` (B3) | `3` |
| 3 | `3` | `1` | `[off, off, off]` (B1), `[on, off, on]` (B2), `[off, on, off]` (B3), `[off, on, on]` (B4) | `4` |

**Constraints:** `1 <= n <= 1000` · `0 <= presses <= 1000`

---

## Key Intuition: Why Only `min(n, 3)` Bulbs Matter

Let $v_j \in \{0,1\}^4$ denote which of `(B1, B2, B3, B4)` affect bulb $j$:
- $v_1 = (1, 0, 1, 1)$ (odd, $3k+1$)
- $v_2 = (1, 1, 0, 0)$ (even, not $3k+1$)
- $v_3 = (1, 0, 1, 0)$ (odd, not $3k+1$)
- $v_4 = (1, 1, 0, 1) = v_1 \oplus v_2 \oplus v_3$
- $v_5 = (1, 0, 1, 0) = v_3$, and $v_6 = (1, 1, 0, 0) = v_2$

For every $j \ge 7$, $j \equiv j - 6 \pmod 6$, so $v_j = v_{j - 6}$. Thus **every bulb $j \ge 4$ is a fixed XOR function of Bulbs 1, 2, and 3**!

<p align="center">
  <img src="assets/bulb_basis_3d.svg" alt="3D isometric diagram showing the 3-bulb independent basis and period-6 bulb mirrors" width="100%" />
</p>

> [!IMPORTANT]
> **Two linear dependencies collapse the entire problem:**
> 1. **Button redundancy:** $B_1 = B_2 \oplus B_3$, so at most $2^3 = 8$ distinct button parity effects exist.
> 2. **Bulb redundancy:** Only Bulbs `1..min(n, 3)` are independent, capping the answer at `2^min(n, 3) <= 8`.

### Decision Flowchart

```mermaid
flowchart TD
    A["Input: n, presses"] --> B{"presses == 0?"}
    B -- Yes --> C["Return 1 (initial all-ON)"]
    B -- No --> D{"n == 1?"}
    D -- Yes --> E["Return 2 (ON / OFF)"]
    D -- No --> F{"n == 2?"}
    F -- Yes --> G{"presses == 1?"}
    G -- Yes --> H["Return 3"]
    G -- No --> I["Return 4"]
    F -- No --> J{"presses == 1?"}
    J -- Yes --> K["Return 4"]
    J -- No --> L{"presses == 2?"}
    L -- Yes --> M["Return 7 (011 missed)"]
    L -- No --> N["Return 8 (all 2^3 states)"]
```

---

## 3 Approaches Compared

### Approach 1 · Brute Force (BFS State-Space Search on Period-6 Mask)
- Reduce `n` to `m = min(n, 6)` using `lcm(1, 2, 3) = 6`.
- Represent bulb statuses as an `m`-bit mask starting at `(1 << m) - 1`.
- Perform `presses` layers of BFS, XORing every state in the current layer with the 4 button masks (`B1, B2, B3, B4`) to build `next_states`.

```python
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        m = min(n, 6)
        b1 = (1 << m) - 1
        b2 = 0
        b3 = 0
        b4 = 0
        for idx in range(m):
            label = idx + 1
            if label % 2 == 0:
                b2 |= 1 << idx
            else:
                b3 |= 1 << idx
            if label % 3 == 1:
                b4 |= 1 << idx

        buttons = (b1, b2, b3, b4)
        states = {b1}

        for _ in range(presses):
            next_states = set()
            for state in states:
                for mask in buttons:
                    next_states.add(state ^ mask)
            states = next_states

        return len(states)
```

### Approach 2 · Better (Bitmask Parity Enumeration of 16 Button Subsets)
- Restrict to the `m = min(n, 3)` independent basis bulbs (`all_on = (1 << m) - 1`).
- Since button operations commute and cancel in pairs, iterate over all `2^4 = 16` subsets `comb` of `{B1, B2, B3, B4}`.
- A subset with `used` active buttons can be executed in `presses` moves iff `used <= presses` and `(presses - used) % 2 == 0`.

```python
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        m = min(n, 3)
        all_on = (1 << m) - 1
        buttons = (all_on, 0b010 & all_on, 0b101 & all_on, 0b001 & all_on)

        seen = set()
        for comb in range(16):
            used = 0
            flip_mask = 0
            for i in range(4):
                if (comb >> i) & 1:
                    used += 1
                    flip_mask ^= buttons[i]
            if used <= presses and (presses - used) % 2 == 0:
                seen.add(all_on ^ flip_mask)

        return len(seen)
```

### Approach 3 · Optimal (Closed-Form `O(1)` Math Case Reduction) ⭐ Optimal
- Evaluate the exact reachable subset count over the `min(n, 3)` hypercube in constant time (`O(1)` time, `O(1)` space) with zero loops or sets.

```python
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8
```

> [!TIP]
> Notice why **DFS with memoization** over `(remaining_presses, state)` also visits the exact same bounded state space (`<= 8` masks per depth) as BFS in Approach 1 — both naturally collapse once states are deduplicated.

---

## Visual Dry Run (`n >= 3`)

```mermaid
flowchart LR
    P0["presses = 0\n1 state: {111}"] --> P1["presses = 1\n4 states: B1, B2, B3, B4"]
    P1 --> P2["presses = 2\n7 states: all except 011"]
    P2 --> P3["presses >= 3\n8 states: full {0,1}^3 cube"]
```

<p align="center">
  <img src="assets/state_lattice_3d.svg" alt="3D isometric boolean hypercube showing reachable states for presses 0, 1, 2, and 3+" width="100%" />
</p>

| `presses` | Distinct `[b1, b2, b3]` States Reached | Count | Why? |
| :-: | :--- | :-: | :--- |
| `0` | `111` | `1` | Initial all-ON state only |
| `1` | `000` (B1), `101` (B2), `010` (B3), `011` (B4) | `4` | Each of the 4 buttons gives a distinct 3-bulb mask |
| `2` | `111` (same×2), `000` (B2+B3), `101` (B1+B3), `010` (B1+B2), `100` (B1+B4), `001` (B2+B4), `110` (B3+B4) | `7` | Only `011` (`[OFF, ON, ON]`) is unreachable in 2 presses |
| `>= 3` | All 8 vertices of `{0, 1}^3` (`011` via `B4+B1+B1` for `p=3`, `B1+B2+B3+B4` for `p=4`) | `8` | Full 3-bit cube unlocked |

---

<details>
<summary><b>Edge Cases &amp; GF(2) Linear Independence Proof (click to expand)</b></summary>

1. **`presses == 0`:** Regardless of `n`, zero switches are flipped, so only `[1, 1, ..., 1]` exists → `1`.
2. **`n == 1, presses >= 1`:** `B1`, `B3`, and `B4` all flip bulb 1 (`OFF`), while `B2` leaves bulb 1 untouched (`ON`). Thus `presses >= 1` always produces both `{0, 1}` → `2`.
3. **`n == 2`:** On `{b1, b2}`, the button masks are `B1 = 11`, `B2 = 01`, `B3 = 10`, `B4 = 10`.
   - At `presses == 1`, no button leaves `[1, 1]` unchanged, so `[1, 1]` is missing → `3` states.
   - At `presses >= 2`, `B1+B1` restores `11`, `B1+B2` gives `01`, `B1+B3` gives `10`, and `B2+B3` gives `00` → all `4` states.
4. **Why `011` is missed at `n >= 3, presses == 2`:**
   `011` flips only bulb 1 (`flip_mask = 100 = B4`). The unique parity combinations producing `100` in `{B1, B2, B3, B4}` are `(0,0,0,1)` (weight 1) and `(1,1,1,1)` (weight 4) since `B1 ^ B2 ^ B3 = 000`. Neither has weight `<= 2` with `(2 - weight)` even! At `presses = 3`, weight `1` becomes valid (`3 - 1 = 2` is even); at `presses >= 4`, weight `4` becomes valid too.

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. BFS on Period-6 Mask | `O(presses)` | `O(1)` | BFS + Bitmask | Simulates `presses` layers over `<= 8` masks |
| 2. 16-Subset Parity Enumeration | `O(1)` | `O(1)` | Bit Manipulation | Checks `2^4 = 16` subsets on `min(n, 3)` basis |
| 3. **Closed-Form Case Reduction** ⭐ | `O(1)` | `O(1)` | Math / GF(2) | Direct 6-branch formula |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 16 common tests (3 approaches) and 180 differential tests passed!
```
