"""
LeetCode 672: Bulb Switcher II
Difficulty: Medium
Topics: Math, Bit Manipulation, Depth-First Search, Breadth-First Search
Date: 2026-12-25
URL: https://leetcode.com/problems/bulb-switcher-ii/

Contains 3 distinct approaches:
1. Brute Force: Layer-by-layer BFS state-space search over the period-6 bulb mask
2. Better: Bitmask parity enumeration over all 2^4 = 16 button subsets
3. Optimal: Closed-form O(1) math reduction using the 3-bulb basis
"""

from typing import Set, Tuple


class Solution:
    # ------------------------------------------------------------------
    # Approach 1: Brute Force (BFS State-Space Search on Period-6 Mask)
    # ------------------------------------------------------------------
    def flipLights_bfs(self, n: int, presses: int) -> int:
        """
        Idea:
            Button 1 has period 1, Buttons 2 & 3 have period 2, and Button 4 has
            period 3, so all bulb behaviors repeat every lcm(1, 2, 3) = 6 bulbs.
            Reduce the bulb count to m = min(n, 6), represent bulb states as an
            m-bit integer (starting at all 1s), and run `presses` layers of BFS
            applying each of the 4 button XOR masks.

        Time Complexity:
            O(presses * min(n, 6) + presses * S) where S <= 8 is the reachable
            state count per layer (effectively O(presses)).
        Space Complexity:
            O(S) = O(1) since at most 8 distinct bulb states are ever reachable.
        """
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

        buttons: Tuple[int, int, int, int] = (b1, b2, b3, b4)
        states: Set[int] = {b1}

        for _ in range(presses):
            next_states: Set[int] = set()
            for state in states:
                for mask in buttons:
                    next_states.add(state ^ mask)
            states = next_states

        return len(states)

    # ------------------------------------------------------------------
    # Approach 2: Better (Bitmask Parity Enumeration of 16 Button Subsets)
    # ------------------------------------------------------------------
    def flipLights_bitmask(self, n: int, presses: int) -> int:
        """
        Idea:
            Button presses commute and pressing the same button twice cancels out.
            Moreover, every bulb j >= 4 is uniquely determined by the first
            m = min(n, 3) bulbs (v_4 = v_1 ^ v_2 ^ v_3, v_5 = v_3, v_6 = v_2).
            Enumerate all 2^4 = 16 button parity subsets `comb` in [0, 15]. A subset
            with `used` active buttons is achievable in `presses` moves iff
            `used <= presses` and `(presses - used) % 2 == 0` (remaining moves
            cancel in pairs). Apply the resulting XOR mask to the m-bit state.

        Time Complexity:
            O(1), constant 16 iterations.
        Space Complexity:
            O(1), storing at most 8 distinct 3-bit masks.
        """
        m = min(n, 3)
        all_on = (1 << m) - 1
        # Toggle masks restricted to the first m bulbs (1-indexed labels 1..m):
        # B1: all bulbs, B2: even (label 2), B3: odd (labels 1, 3), B4: 3k+1 (label 1)
        buttons: Tuple[int, int, int, int] = (
            all_on,
            0b010 & all_on,
            0b101 & all_on,
            0b001 & all_on,
        )

        seen: Set[int] = set()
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

    # ------------------------------------------------------------------
    # Approach 3: Optimal (Closed-Form O(1) Math Case Reduction)
    # ------------------------------------------------------------------
    def flipLights(self, n: int, presses: int) -> int:
        """
        Idea:
            Using the min(n, 3) linear basis over GF(2):
            - If presses == 0: only the initial all-ON state is reachable -> 1.
            - If n == 1: bulb 1 can be ON or OFF -> 2.
            - If n == 2: 1 press reaches 3 states (all except [ON, ON]);
              2+ presses reach all 4 states -> 3 if presses == 1 else 4.
            - If n >= 3: 1 press reaches 4 states; 2 presses reach 7 states
              (only [OFF, ON, ON] requires odd parity and is missed);
              3+ presses reach all 2^3 = 8 states.

        Time Complexity:
            O(1).
        Space Complexity:
            O(1).
        """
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


def _run_tests() -> None:
    sol = Solution()

    common_cases = [
        (1, 0, 1),
        (1, 1, 2),
        (1, 2, 2),
        (1, 1000, 2),
        (2, 0, 1),
        (2, 1, 3),
        (2, 2, 4),
        (2, 3, 4),
        (3, 0, 1),
        (3, 1, 4),
        (3, 2, 7),
        (3, 3, 8),
        (3, 4, 8),
        (4, 2, 7),
        (6, 3, 8),
        (1000, 1000, 8),
    ]

    for n, presses, expected in common_cases:
        res_bfs = sol.flipLights_bfs(n, presses)
        res_bit = sol.flipLights_bitmask(n, presses)
        res_opt = sol.flipLights(n, presses)
        assert res_bfs == expected, f"BFS failed on ({n}, {presses}): got {res_bfs}, expected {expected}"
        assert res_bit == expected, f"Bitmask failed on ({n}, {presses}): got {res_bit}, expected {expected}"
        assert res_opt == expected, f"Math failed on ({n}, {presses}): got {res_opt}, expected {expected}"

    # Exhaustive differential grid across small & medium (n, presses)
    diff_count = 0
    for n in range(1, 16):
        for presses in range(0, 12):
            expected = sol.flipLights(n, presses)
            assert sol.flipLights_bfs(n, presses) == expected
            assert sol.flipLights_bitmask(n, presses) == expected
            diff_count += 1

    print(
        f"All {len(common_cases)} common tests (3 approaches) and "
        f"{diff_count} differential tests passed!"
    )


if __name__ == "__main__":
    _run_tests()
