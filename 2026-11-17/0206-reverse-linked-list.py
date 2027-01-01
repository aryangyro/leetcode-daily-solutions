# 206. Reverse Linked List (Easy)
# Idea: walk the list once, flipping each node's next pointer to point at
# the node before it. Keep prev as the new head as we go.
from typing import Optional


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reverseList(self, head: Optional[object]) -> Optional[object]:
        prev = None
        cur = head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        return prev
