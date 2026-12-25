# Only the first few bulbs can differ: the four buttons repeat with period 6,
# and pressing any button twice cancels out, so the number of reachable
# configurations depends only on small cases of n and presses.
# n == 1: 1 if no presses, else 2. n == 2: 1, 3, 4 for 0, 1, 2+ presses.
# n >= 3: 1, 4, 7, 8 for 0, 1, 2, 3+ presses.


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
