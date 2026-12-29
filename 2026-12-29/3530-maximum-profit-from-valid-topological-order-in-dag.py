# DP over subsets of the nodes that appear in some edge: dp[pos] maps
# (placed set, isolated nodes placed) to the best profit so far, where
# pos is how many positions are filled. Isolated nodes have no ordering
# constraints, so they are always placed smallest-score first and only
# their count matters, which keeps the state space small.
from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        touched = [False] * n
        for u, v in edges:
            touched[u] = touched[v] = True
        iso = sorted(score[i] for i in range(n) if not touched[i])
        nodes = [i for i in range(n) if touched[i]]
        index = {node: i for i, node in enumerate(nodes)}
        m = len(nodes)
        prereq = [0] * m
        for u, v in edges:
            prereq[index[v]] |= 1 << index[u]
        scores = [score[node] for node in nodes]
        full = (1 << m) - 1

        # Key packs the placed-set mask and the isolated count (<= 22).
        dp = [dict() for _ in range(n + 1)]
        dp[0][0] = 0
        for pos in range(n):
            nxt = dp[pos + 1]
            nxt_get = nxt.get
            place = pos + 1
            for key, val in dp[pos].items():
                mask, k = key >> 5, key & 31
                if k < len(iso):
                    nk = key + 1
                    cand = val + iso[k] * place
                    if cand > nxt_get(nk, -1):
                        nxt[nk] = cand
                remaining = full ^ mask
                while remaining:
                    bit = remaining & -remaining
                    remaining ^= bit
                    i = bit.bit_length() - 1
                    if prereq[i] & ~mask == 0:
                        nk = ((mask | bit) << 5) | k
                        cand = val + scores[i] * place
                        if cand > nxt_get(nk, -1):
                            nxt[nk] = cand
        return dp[n][(full << 5) | len(iso)]
