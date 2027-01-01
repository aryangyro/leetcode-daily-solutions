# LeetCode 49 - Group Anagrams (Medium)
# Idea: words that are anagrams share the same sorted letters, so group by
# the sorted word as the key.
from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for w in strs:
            groups[''.join(sorted(w))].append(w)
        return list(groups.values())


if __name__ == "__main__":
    sol = Solution()
    print(sorted(map(sorted, sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))))
    # [['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
    print(sol.groupAnagrams([""]))       # [[""]]
    print(sol.groupAnagrams(["a"]))      # [["a"]]
    print(sol.groupAnagrams([]))         # []
