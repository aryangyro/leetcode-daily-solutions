# Bulb i is toggled once per divisor of i, so it ends on only when it has an
# odd number of divisors, which happens exactly for perfect squares.
# The count of squares up to n is floor(sqrt(n)).
from math import isqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return isqrt(n)
