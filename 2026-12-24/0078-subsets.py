# Build the power set iteratively: start with the empty subset, and for each
# number, add a copy of every existing subset with that number appended.
# This doubles the list each round, giving all 2^n subsets exactly once.
from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [[]]
        for num in nums:
            result += [subset + [num] for subset in result]
        return result
