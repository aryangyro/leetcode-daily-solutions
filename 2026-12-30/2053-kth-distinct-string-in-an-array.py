# 2053. Kth Distinct String in an Array (Easy, Daily Challenge Dec 30, 2026)
# Idea: count how often each string appears, then walk the array in order
# and pick out the strings whose count is exactly 1; return the kth one.
from collections import Counter
from typing import List

class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        counts = Counter(arr)
        seen = 0
        for s in arr:
            if counts[s] == 1:
                seen += 1
                if seen == k:
                    return s
        return ""
