# ans[i] = ans[i >> 1] + (i & 1): dropping the lowest bit gives a smaller
# number whose popcount is already known, then add that bit back.


class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = [0] * (n + 1)
        for i in range(1, n + 1):
            ans[i] = ans[i >> 1] + (i & 1)
        return ans
