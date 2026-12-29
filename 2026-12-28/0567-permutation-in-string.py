# Slide a window of len(s1) over s2 and compare letter counts.
from collections import Counter


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        need = Counter(s1)
        window = Counter(s2[:len(s1)])
        if window == need:
            return True
        for i in range(len(s1), len(s2)):
            window[s2[i]] += 1
            out = s2[i - len(s1)]
            window[out] -= 1
            if window[out] == 0:
                del window[out]
            if window == need:
                return True
        return False
