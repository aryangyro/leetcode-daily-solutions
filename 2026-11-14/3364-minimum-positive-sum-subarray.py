# 3364. Minimum Positive Sum Subarray (Easy, Daily Challenge Nov 14, 2026)
# Idea: prefix sums, then check every subarray whose length is between l and r
# and keep the smallest sum that is still > 0. n <= 100, so O(n^2) is fine.
# If no such subarray exists, return -1.
from typing import List

class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        pref = [0]
        for x in nums:
            pref.append(pref[-1] + x)
        best = float("inf")
        for i in range(len(nums)):
            for j in range(i + l, min(len(nums), i + r) + 1):
                s = pref[j] - pref[i]
                if s > 0:
                    best = min(best, s)
        return -1 if best == float("inf") else best
