# 319. Bulb Switcher

<p align="center">
  <img src="https://img.shields.io/badge/Date-2026--12--24-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3.9+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
  <img src="https://img.shields.io/badge/Topic-Math-8b5cf6?style=for-the-badge" alt="Math" />
  <img src="https://img.shields.io/badge/Topic-Brainteaser-ec4899?style=for-the-badge" alt="Brainteaser" />
</p>

<p align="center">
  <img src="assets/bulb_switcher_3d.svg" alt="3D isometric visualization of LeetCode 319 Bulb Switcher showing perfect squares 1, 4, 9 glowing ON for n = 9" width="100%" />
</p>

- **LeetCode Link:** [319. Bulb Switcher](https://leetcode.com/problems/bulb-switcher/)
- **Code:** [`solution.py`](solution.py) (3 distinct approaches + runnable test suite)
- **Daily Folder:** [`daily_problems/2026-12-24/`](../../../daily_problems/2026-12-24/)
- **Topic Folder(s):**
  - [`topics/math/319-bulb-switcher/`](../../math/319-bulb-switcher/)
  - [`topics/brainteaser/319-bulb-switcher/`](../../brainteaser/319-bulb-switcher/)

---

## Problem Statement

There are `n` bulbs that are initially **off**.
1. In round `1`, you turn **on** all the bulbs.
2. In round `2`, you turn **off** every second bulb.
3. In round `i` (`1 <= i <= n`), you **toggle** every `i`-th bulb (turning on if off, off if on).
4. In round `n`, you only toggle the last bulb.

Return *the number of bulbs that are on after `n` rounds*.

> [!NOTE]
> Since `n` can be as large as `10^9`, simulating all `n` rounds in `O(n log n)` time or allocating an `O(n)` array will exceed both time and memory limits. We need a mathematical or logarithmic-time reduction.

### Examples

| # | `n` | Round-by-Round Bulb States (`1..n`) | Output | Explanation |
| :-: | :-: | :--- | :-: | :--- |
| 1 | `3` | `[off,off,off]` → `[on,on,on]` → `[on,off,on]` → `[on,off,off]` | `1` | Only bulb `1` (`1^2`) ends ON |
| 2 | `0` | `[]` | `0` | Zero bulbs exist |
| 3 | `1` | `[off]` → `[on]` | `1` | Bulb `1` (`1^2`) is toggled once and stays ON |

**Constraints:** `0 <= n <= 10^9`

---

## Key Intuition: Divisor-Pair Cancellation

Consider any single bulb `k` (`1 <= k <= n`), which starts **OFF**:
- Bulb `k` is toggled during round `r` **if and only if** `r` is a divisor of `k`.
- Therefore, bulb `k` ends **ON** after `n` rounds if and only if `k` has an **odd** number of positive divisors.
- Every divisor `d` of `k` pairs naturally with `k / d`:
  - If `d != k / d`, the two toggles `(d, k / d)` **cancel each other out** (`OFF -> ON -> OFF`).
  - Only when `d == k / d` (meaning `k = d^2`, a **perfect square**) does a divisor have **no distinct partner**, leaving an **odd** total toggle count!

Hence, the number of bulbs left ON is simply the count of perfect squares `1^2, 2^2, ..., m^2 <= n`, which equals **`floor(sqrt(n))`**.

<p align="center">
  <img src="assets/divisor_pairing_3d.svg" alt="3D isometric comparison of divisor-pair cancellation for non-square k=6 vs perfect square k=9" width="100%" />
</p>

> [!IMPORTANT]
> **Why `r <= n` never misses a divisor of `k`:** Every divisor `d` of `k` satisfies `1 <= d <= k <= n`, so all divisors of `k` appear as rounds `1..n`. No factor of `k` is skipped!

### Decision & Derivation Flowcharts

```mermaid
flowchart TD
    A["Input n (0 <= n <= 10^9)"] --> B{"n <= 1?"}
    B -- Yes --> C["Return n (0 or 1)"]
    B -- No --> D["Bulb k ends ON iff\nnumber of divisors(k) is ODD"]
    D --> E["Divisors pair as (d, k/d)\nexcept when d^2 = k"]
    E --> F["Count m with 1 <= m^2 <= n"]
    F --> G["Return floor(sqrt(n)) via math.isqrt(n)"]
```

```mermaid
flowchart LR
    R0["Initial: 9 OFF\n0 0 0 0 0 0 0 0 0"] --> R1["Round 1 (step 1)\n1 1 1 1 1 1 1 1 1"]
    R1 --> R2["Round 2 (step 2)\n1 0 1 0 1 0 1 0 1"]
    R2 --> R3["Round 3 (step 3)\n1 0 0 0 1 1 1 0 0"]
    R3 --> R9["Rounds 4..9\n1 0 0 1 0 0 0 0 1"]
```

---

## 3 Approaches Compared

### Approach 1 · Brute Force (Round-by-Round Toggle Simulation)
- Allocate a boolean array `bulbs` of size `n` initialized to `False`.
- For each round `step` from `1` to `n`, flip every index `step - 1, 2*step - 1, ...` and sum `bulbs` at the end.
- **Limitation:** `O(n log n)` time and `O(n)` memory — times out / OOMs for `n = 10^9`.

```python
class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n <= 0:
            return 0

        bulbs = [False] * n
        for step in range(1, n + 1):
            for idx in range(step - 1, n, step):
                bulbs[idx] = not bulbs[idx]
        return sum(bulbs)
```

### Approach 2 · Better (Divisor-Parity Insight + Binary Search)
- Using the insight that only perfect squares `1^2, 2^2, ..., m^2 <= n` stay ON, we want the largest integer `m` such that `m * m <= n`.
- Binary search over `[1, n]` using exact integer multiplication `mid * mid` — immune to floating-point inaccuracies.

```python
class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n <= 1:
            return n

        low, high = 1, n
        ans = 1
        while low <= high:
            mid = low + (high - low) // 2
            sq = mid * mid
            if sq == n:
                return mid
            if sq < n:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
        return ans
```

### Approach 3 · Optimal (Exact Integer Square Root) ⭐ Optimal
- Compute `floor(sqrt(n))` directly in `O(1)` time (for 32-bit `n`) and `O(1)` space using Python's built-in exact integer square root `math.isqrt(n)`.

```python
class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.isqrt(n)
```

> [!TIP]
> Prefer `math.isqrt(n)` (or integer binary search) over `int(n ** 0.5)`: IEEE-754 64-bit floats only have 53 bits of significand precision, so `int(math.sqrt(n))` can round down off-by-one on very large integers (`> 2^53`), whereas `math.isqrt(n)` is exact for arbitrary-precision integers.

---

## Dry Run Table (`n = 9`)

| Bulb `k` | Rounds That Toggle `k` (Divisors) | Total Toggles | Parity | Final State | Perfect Square? |
| :-: | :--- | :-: | :-: | :-: | :-: |
| `1` | `1` | `1` | Odd | **ON** 🟡 | ✅ `1^2` |
| `2` | `1, 2` | `2` | Even | OFF | — |
| `3` | `1, 3` | `2` | Even | OFF | — |
| `4` | `1, 2, 4` | `3` | Odd | **ON** 🟡 | ✅ `2^2` |
| `5` | `1, 5` | `2` | Even | OFF | — |
| `6` | `1, 2, 3, 6` | `4` | Even | OFF | — |
| `7` | `1, 7` | `2` | Even | OFF | — |
| `8` | `1, 2, 4, 8` | `4` | Even | OFF | — |
| `9` | `1, 3, 9` | `3` | Odd | **ON** 🟡 | ✅ `3^2` |

Total bulbs ON for `n = 9`: **`3`** (`math.isqrt(9) == 3`).

---

<details>
<summary><b>Edge Cases &amp; Algebraic Proof (click to expand)</b></summary>

1. **`n = 0`:** No bulbs exist; `math.isqrt(0)` returns `0`.
2. **`n = 1`:** One bulb, one round (`[on]`); `math.isqrt(1)` returns `1`.
3. **Just below vs at a perfect square (`n = 99` vs `n = 100`):**
   - `n = 99`: perfect squares are `1^2..9^2` (`81 <= 99 < 100`), so `isqrt(99) = 9`.
   - `n = 100`: adds `10^2 = 100`, so `isqrt(100) = 10`.
4. **Proof that `d(k)` is odd iff `k` is a perfect square:**
   Let `k = p1^e1 * p2^e2 * ... * pt^et` be the prime factorization of `k`.
   The total number of positive divisors is `d(k) = (e1 + 1) * (e2 + 1) * ... * (et + 1)`.
   A product of integers is **odd** if and only if **every** factor `(ei + 1)` is odd, which holds if and only if every exponent `ei` is **even** — i.e., `k` is a perfect square.
   Counting all `m >= 1` with `m^2 <= n` gives `1 <= m <= floor(sqrt(n))`, so exactly `floor(sqrt(n))` bulbs stay ON.

</details>

---

## Complexity Summary

| Approach | Time Complexity | Space Complexity | Paradigm | Notes |
| :--- | :---: | :---: | :--- | :--- |
| 1. Round-by-Round Simulation | `O(n log n)` | `O(n)` | Brute Force | Harmonic sum `n/1 + n/2 + ... + n/n` |
| 2. Binary Search on `m^2 <= n` | `O(log n)` | `O(1)` | Binary Search + Math | Overflow-free in Python, exact integer math |
| 3. **Exact Integer `math.isqrt(n)`** ⭐ | `O(1)` *(32-bit `n`)* | `O(1)` | Math + Brainteaser | Newton's integer sqrt (`O(log log n)` bit-wise) |

---

## Run Tests Locally

```bash
python3 solution.py
```

```text
All 101 exhaustive simulation checks (0..100) and 16 boundary/large-n tests passed!
```
