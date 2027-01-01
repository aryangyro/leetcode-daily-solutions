# 1143. Longest Common Subsequence (Medium)
# Idea: classic DP with one row. dp[j] is the LCS length for the processed
# prefix of text1 against text2[:j]; matching chars extend the diagonal.
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if len(text1) < len(text2):
            text1, text2 = text2, text1
        dp = [0] * (len(text2) + 1)
        for a in text1:
            prev = 0
            for j, b in enumerate(text2, 1):
                cur = dp[j]
                if a == b:
                    dp[j] = prev + 1
                else:
                    dp[j] = max(dp[j], dp[j - 1])
                prev = cur
        return dp[-1]
