# A tree is symmetric when its left and right subtrees mirror each other:
# paired nodes must have equal values, and the left node's left child pairs
# with the right node's right child (and vice versa). Check pairs with a stack.
from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        stack = [(root.left, root.right)]
        while stack:
            a, b = stack.pop()
            if a is None and b is None:
                continue
            if a is None or b is None or a.val != b.val:
                return False
            stack.append((a.left, b.right))
            stack.append((a.right, b.left))
        return True
