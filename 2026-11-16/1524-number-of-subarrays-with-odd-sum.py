# 1524. Number of Subarrays with Odd Sum (Medium)
# Idea: a subarray sum is odd exactly when its two prefix sums have different
# parity. Count how many even/odd prefixes seen so far; each new prefix pairs
# with all earlier prefixes of the opposite parity.
from typing import List

class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        MOD = 10 ** 9 + 7
        even = 1  # empty prefix
        odd = 0
        pref = 0
        ans = 0
        for x in arr:
            pref += x
            if pref % 2 == 0:
                ans += odd
                even += 1
            else:
                ans += even
                odd += 1
        return ans % MOD
