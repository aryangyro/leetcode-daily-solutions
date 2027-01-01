# 70. Climbing Stairs (Easy)
# Idea: from each step you can come from 1 or 2 steps below, so the count
# follows the Fibonacci pattern. Keep just the last two counts.
class Solution:
    def climbStairs(self, n: int) -> int:
        a, b = 1, 1
        for _ in range(n - 1):
            a, b = b, a + b
        return b
