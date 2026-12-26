# Stack scan: if the top of the stack equals the current character,
# they cancel each other, so pop; otherwise push the character.
# The stack at the end is the fully reduced string.


class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack and stack[-1] == ch:
                stack.pop()
            else:
                stack.append(ch)
        return "".join(stack)
