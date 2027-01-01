# 2911. Minimum Changes to Make K Semi-palindromes (Hard, Daily Challenge Nov 17, 2026)
# Idea: first work out, for every substring, the cheapest way to turn it into
# a semi-palindrome. A substring is a semi-palindrome for some proper divisor
# d of its length if, for each remainder mod d, the characters at those
# positions read as a palindrome. The cost for that d is just the number of
# mismatched pairs inside those groups, and we take the best d. Then a plain
# partition DP splits s into k pieces with the smallest total cost.
# Each piece must be at least 2 long (a 1-letter string has no valid d).
from typing import List


class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n = len(s)

        def piece_cost(l: int, r: int) -> int:
            # cheapest changes to make s[l:r+1] a semi-palindrome
            t = s[l:r + 1]
            m = len(t)
            best = float("inf")
            for d in range(1, m):
                if m % d != 0:
                    continue
                cost = 0
                for rem in range(d):
                    group = t[rem::d]
                    for i in range(len(group) // 2):
                        if group[i] != group[-1 - i]:
                            cost += 1
                best = min(best, cost)
            return best

        # Precompute every substring's cost once, instead of redoing it
        # for every partition the DP tries.
        cost = [[0] * n for _ in range(n)]
        for l in range(n):
            for r in range(l + 1, n):
                cost[l][r] = piece_cost(l, r)

        INF = 10 ** 9
        # f[i][p] = cheapest cost to split the first i chars into p pieces
        f = [[INF] * (k + 1) for _ in range(n + 1)]
        f[0][0] = 0
        for i in range(1, n + 1):
            for p in range(1, k + 1):
                # last piece is s[h:i], at least 2 long
                for h in range(i - 1):
                    if f[h][p - 1] < INF:
                        f[i][p] = min(f[i][p], f[h][p - 1] + cost[h][i - 1])
        return f[n][k]
