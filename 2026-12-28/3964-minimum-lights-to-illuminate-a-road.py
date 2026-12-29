# Mark positions already lit by existing bulbs with a difference array,
# then greedily add a bulb covering the first dark position and the next two.
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                lo = max(0, i - v)
                hi = min(n - 1, i + v)
                diff[lo] += 1
                diff[hi + 1] -= 1
        covered = []
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered.append(cur > 0)
        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
            else:
                ans += 1
                i += 3
        return ans
