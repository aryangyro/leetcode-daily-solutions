# 763. Partition Labels (Medium)
# Idea: record the last index of each letter. Scan once, extending the
# current part to the farthest last-occurrence seen; when the scan
# reaches that end, the part is closed and its size is recorded.
from typing import List


class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last = {c: i for i, c in enumerate(s)}
        ans = []
        start = end = 0
        for i, c in enumerate(s):
            end = max(end, last[c])
            if i == end:
                ans.append(end - start + 1)
                start = i + 1
        return ans
