# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find half
        slow = fast = head
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Slow should point to the middle of the list
        second = slow.next

        # Reverse from mid onwards
        prev = slow.next = None
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp

        # Head and Prev are two separate lists, merge them alternating
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2