# LeetCode 3041 - Maximize Consecutive Elements in an Array After Modification (Hard)
# Daily Challenge 2026-11-20
# Idea: sort the distinct values and run a DP over them. For each value v,
# track the best consecutive chain ending at v, either using an element equal
# to v or one equal to v-1 bumped up by 1. Only a leftover duplicate lets a
# chain reuse the same value twice.
from collections import Counter
from typing import List

class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        cnt = Counter(nums)
        # Values that can be covered: v itself, or v-1 increased to v
        vals = sorted(set(cnt) | {v + 1 for v in cnt})
        NEG = -10**9
        ans = 0
        prev_v = None
        dp0_prev = NEG  # chain ending at prev, prev covered by a prev element
        dp1_prev = NEG  # chain ending at prev, prev covered by a prev-1 element
        for v in vals:
            c = cnt.get(v, 0)
            c_prev = cnt.get(v - 1, 0)
            # start a new chain of length 1 ending at v
            dp0 = 1 if c > 0 else NEG
            dp1 = 1 if c_prev > 0 else NEG
            if prev_v is not None and prev_v == v - 1:
                best_prev = max(dp0_prev, dp1_prev)
                if best_prev != NEG and c > 0:
                    dp0 = max(dp0, best_prev + 1)
                # extend using a leftover prev element (value prev) increased to v
                if dp0_prev != NEG and cnt.get(prev_v, 0) >= 2:
                    dp1 = max(dp1, dp0_prev + 1)
                if dp1_prev != NEG and cnt.get(prev_v, 0) >= 1:
                    dp1 = max(dp1, dp1_prev + 1)
            ans = max(ans, dp0, dp1)
            prev_v, dp0_prev, dp1_prev = v, dp0, dp1
        return ans
