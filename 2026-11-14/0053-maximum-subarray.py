# 53. Maximum Subarray (Medium)
# Idea: Kadane's algorithm - keep the best sum of a subarray ending here,
# restart it at the current element whenever the running sum goes negative.
from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best = cur = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x)
            best = max(best, cur)
        return best
