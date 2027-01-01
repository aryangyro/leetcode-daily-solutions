# 268. Missing Number (Easy)
# Idea: the numbers are 0..n with one missing, so their sum should be
# n * (n + 1) // 2. The missing one is just that total minus the actual sum.
from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)
