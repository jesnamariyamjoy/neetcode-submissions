import math


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head

        while curr and curr.next:
            nxt = curr.next
            gcd_val = math.gcd(curr.val, nxt.val)
            curr.next = ListNode(gcd_val, nxt)
            curr = nxt

        return head