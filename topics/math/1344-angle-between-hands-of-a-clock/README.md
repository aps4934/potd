# 1344. Angle Between Hands of a Clock

<p align="center">
  <img src="https://img.shields.io/badge/Solved-2026--06--18-0ea5e9?style=for-the-badge" alt="Date" />
  <img src="https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=for-the-badge" alt="Difficulty" />
  <img src="https://img.shields.io/badge/Language-Python_3-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Solutions-3_Approaches-10b981?style=for-the-badge" alt="3 Approaches" />
</p>

- **LeetCode:** [Angle Between Hands of a Clock](https://leetcode.com/problems/angle-between-hands-of-a-clock/)
- **Topics:** Math
- **Code:** [`solution.py`](solution.py) (3 distinct tested Python approaches)
- **C11 + Pseudocode:** [Companion notes in `aps4934/dsa`](https://github.com/aps4934/dsa)
- **Topic Folder(s):**
  - [`topics/math/1344-angle-between-hands-of-a-clock/`](../../math/1344-angle-between-hands-of-a-clock/)

<p align="center">
  <img src="assets/lc1344_3d.svg" alt="3D visual solution for #1344 Angle Between Hands of a Clock" width="100%" />
</p>

---

## 3D Visual Solution & Core Idea

Compute minute hand angle `6 * minutes` and hour hand angle `30 * (hour % 12) + 0.5 * minutes`, then return `min(diff, 360 - diff)`.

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

<sub>Reference solution written and verified locally alongside public recent accepted submission on `@aps4934g`.</sub>
