# 1344. Angle Between Hands of a Clock

<p align="center">
  <img src="https://img.shields.io/badge/Problem-%231344-0ea5e9?style=for-the-badge" alt="ID" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Unique-10b981?style=for-the-badge" alt="3 Unique Solutions" />
</p>

<p align="center">
  <img src="assets/lc1344_3d.svg" alt="3D visual solution for #1344 Angle Between Hands of a Clock" width="100%" />
</p>

- **LeetCode Link:** [Angle Between Hands of a Clock](https://leetcode.com/problems/angle-between-hands-of-a-clock/)
- **Topics:** Math
- **Code:** [`solution.py`](solution.py) (3 unique, verified Python approaches)
- **C11 Companion:** [See `aps4934/dsa`](https://github.com/aps4934/dsa)

---

## Detailed Explanation

### Key Insight
> [!IMPORTANT]
> Minute hand moves `6°/min`; hour hand moves `30°/hr + 0.5°/min` (or exact integer math in half-degrees!).

### How the Optimal Approach Works
Compute both angles from 12 o'clock, take `diff = |hAngle - mAngle|`, and return the reflex-adjusted `min(diff, 360 - diff)`.

### Walkthrough Flowchart

```mermaid
flowchart LR
    A["Input &amp; Edge Checks"] --> B["Core Pattern / State"]
    B --> C["Update Optimal Answer"]
    C --> D["Return Result"]
```

---

## 3 Unique Approaches (`solution.py`)

### Approach 1 — `angleClock_relative()`
- Approach 1: Relative angular speed (5.5 deg/min). Time O(1), Space O(1).

### Approach 2 — `angleClock_integer_half()`
- Approach 2: Exact integer math in half-degrees (no rounding error). Time O(1), Space O(1).

### Approach 3 — `angleClock()` ⭐ Optimal
- Approach 3: Direct hour & minute hand angles. Time O(1), Space O(1).

---

## Pseudocode

```text
FUNCTION angleClock(hour, minutes):
  hAngle = (hour MOD 12) * 30 + minutes * 0.5
  mAngle = minutes * 6
  diff = ABS(hAngle - mAngle)
  RETURN MIN(diff, 360 - diff)
```

---

## Dry Run Example

> [!TIP]
> `3:30` → hour `105°`, minute `180°` → `|105 - 180| = 75.0°`.

---

## Edge Cases & Pitfalls

Hour `12` must be treated as `0` (`hour % 12`) so `12:00` returns `0.0°`!

---

## Complexity Comparison

| Approach | Time | Space |
| :--- | :---: | :---: |
| 1. Relative speed | `O(1)` | `O(1)` |
| 2. Integer half-degrees | `O(1)` | `O(1)` |
| 3. Direct hand angles | `O(1)` | `O(1)` |

---

## Run Tests Locally

```bash
python3 solution.py
```
