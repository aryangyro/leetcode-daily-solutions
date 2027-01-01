# 278. First Bad Version (Easy, Daily Challenge Jan 1, 2027)
# Idea: bad versions form a suffix, so binary search for the first bad
# one: if mid is bad the answer is at or before mid, else after mid.
# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:


class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
