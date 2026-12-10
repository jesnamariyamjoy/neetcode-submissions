# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if not head or left == right:
            return head

        dummy = ListNode(0, head)
        prev_left = dummy

        # 1. Move prev_left to the node just before `left`
        for _ in range(left - 1):
            prev_left = prev_left.next

        # 2. Reverse the segment of length (right - left + 1)
        prev = None
        curr = prev_left.next
        sub_tail = curr  # Will become the tail of the reversed segment

        for _ in range(right - left + 1):
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        # 3. Stitch the reversed segment back into the list
        sub_tail.next = curr
        prev_left.next = prev

        return dummy.next