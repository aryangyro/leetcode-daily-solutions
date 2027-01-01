# 1791. Find Center of Star Graph (Easy, Daily Challenge Dec 31, 2026)
# Idea: the center appears in every edge, so it is the node shared by the
# first two edges. Compare the first edge's endpoints with the second edge.
from typing import List


class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        a, b = edges[0]
        c, d = edges[1]
        return a if a == c or a == d else b
