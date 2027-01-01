# LeetCode 2124 - Check if All A's Appears Before All B's (Easy)
# Daily Challenge 2026-11-22
# Idea: once a 'b' shows up, no 'a' may follow. Scan once and remember
# whether we have seen a 'b'; an 'a' after that means false.
class Solution:
    def checkString(self, s: str) -> bool:
        seen_b = False
        for ch in s:
            if ch == 'b':
                seen_b = True
            elif seen_b:
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    print(sol.checkString("aaabbb"))  # True
    print(sol.checkString("abab"))    # False
    print(sol.checkString("bbb"))     # True
    print(sol.checkString("aaa"))     # True
    print(sol.checkString("ba"))      # False
    print(sol.checkString("a"))       # True
