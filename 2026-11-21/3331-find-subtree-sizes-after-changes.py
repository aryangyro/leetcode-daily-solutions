# LeetCode 3331 - Find Subtree Sizes After Changes (Medium)
# Daily Challenge 2026-11-21
# Idea: one DFS down the original tree keeps, for each letter, the nearest
# ancestor seen so far on the current path. That ancestor becomes the node's
# new parent (or it keeps its old parent if none). Then rebuild the tree from
# the new parents and count subtree sizes bottom-up. Iterative, so deep
# trees do not hit the recursion limit.
from typing import List


class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)

        new_parent = parent[:]
        last = [-1] * 26
        stack = [(0, False)]
        saved = {}
        while stack:
            u, exiting = stack.pop()
            c = ord(s[u]) - ord('a')
            if exiting:
                last[c] = saved.pop(u)
                continue
            prev = last[c]
            if prev != -1 and u != 0:
                new_parent[u] = prev
            saved[u] = prev
            last[c] = u
            stack.append((u, True))
            for v in children[u]:
                stack.append((v, False))

        new_children = [[] for _ in range(n)]
        for i in range(1, n):
            new_children[new_parent[i]].append(i)
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            stack.extend(new_children[u])

        ans = [1] * n
        for u in reversed(order):
            for v in new_children[u]:
                ans[u] += ans[v]
        return ans
