# 746. Min Cost Climbing Stairs (Easy)
# Idea: dp[i] is the cheapest cost to reach step i. From i you can come
# from i-1 or i-2, paying that step's cost. Keep only the last two values.
from typing import List


class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        a, b = 0, 0
        for i in range(2, len(cost) + 1):
            a, b = b, min(b + cost[i - 1], a + cost[i - 2])
        return b
