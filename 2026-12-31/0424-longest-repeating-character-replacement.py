# 424. Longest Repeating Character Replacement (Medium)
# Idea: slide a window over s keeping letter counts. The window is valid if
# its length minus the count of its most frequent letter is at most k, since
# those other letters are the ones we would replace. Grow on the right and
# shrink from the left whenever the window becomes invalid.
from collections import Counter


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = Counter()
        left = 0
        best = 0
        max_freq = 0
        for right, ch in enumerate(s):
            counts[ch] += 1
            max_freq = max(max_freq, counts[ch])
            while (right - left + 1) - max_freq > k:
                counts[s[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
