# Sliding window of length len(p) over s, keeping letter counts for the
# window and for p. When the two count arrays match, the window is an
# anagram of p, so record its start index.


class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        n, m = len(s), len(p)
        if m > n:
            return []
        need = [0] * 26
        window = [0] * 26
        for ch in p:
            need[ord(ch) - 97] += 1
        result = []
        for i, ch in enumerate(s):
            window[ord(ch) - 97] += 1
            if i >= m:
                window[ord(s[i - m]) - 97] -= 1
            if i >= m - 1 and window == need:
                result.append(i - m + 1)
        return result
