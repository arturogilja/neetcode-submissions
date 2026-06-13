# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size = 0
        curr = head

        while curr:
            size += 1
            curr = curr.next
        
        index = size - n
        curr = head
        if index == 0:
            return head.next

        i = 0
        while i < index - 1:
            curr = curr.next
            i += 1

        prev, nextt = curr, curr.next.next
        prev.next = nextt

        return head