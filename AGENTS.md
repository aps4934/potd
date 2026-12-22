# Repository Rules — `aps4934/potd`

These rules apply to **every** new and updated problem in this repository.

## 1. No `from __future__ import annotations`
- **Never** include `from __future__ import annotations` (or any `from __future__` import) in `solution.py` or in any `README.md` code block.
- Reason: Pasting code directly into the LeetCode editor prepends LeetCode's wrapper imports above the user's code, which causes:
  `SyntaxError: from __future__ imports must occur at the beginning of the file`.
- Use standard `typing` imports (`List`, `Dict`, `Set`, `Tuple`, `Optional`, etc.) in `solution.py` so code stays **Python 3.9+ compatible** (also avoid Python 3.10+ only APIs like `int.bit_count()`).

## 2. Copy-Paste `class Solution:` Block for Every Approach in `README.md`
- Under the approaches section (minimum 3 distinct approaches: Brute Force / Better / Optimal), **every single approach** MUST include its own standalone, copy-paste-ready Python code block:
  - Starts directly with `class Solution:`
  - Uses the **exact** LeetCode method name and signature (e.g., `def minDeletion(self, s: str, k: int) -> int:`) — no `_brute_force` / `_better` suffixes inside the copy-paste block
  - Clean implementation only (no long docstrings, no `from __future__` imports, no test harness) so a user can copy and paste straight into the LeetCode editor and run it without error
- Mirror the exact same `README.md` (with adjusted relative links) and `solution.py` into every matching `topics/<topic-slug>/<question_id>-<title_slug>/` folder.

## 3. Keep `solution.py` Runnable Locally
- `solution.py` contains all 3+ distinct approaches (e.g., `<method>_brute_force`, `<method>_better`, `<method>`) with complexity docstrings and runnable `if __name__ == "__main__":` assertions.
- Verify **both**:
  1. `python3 solution.py` exits `0`.
  2. Every `class Solution:` block extracted from `README.md` compiles and passes tests when prepended with simulated LeetCode wrapper imports (e.g., `from collections import Counter\nfrom typing import List\n`).
