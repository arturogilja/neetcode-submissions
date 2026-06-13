# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reverseList(head, k):
            new_head, current = None, head
            while k:
                next_node = current.next
                current.next = new_head
                new_head = current

                current = next_node
                k -= 1

            return new_head

        current = head
        tail = None
        new_head = None

        while current:
            count = 0
            current = head

            while count < k and current:
                current = current.next
                count += 1

            if count == k:
                reversed_head = reverseList(head, k)

                if not new_head:
                    new_head = reversed_head

                if tail:
                    tail.next = reversed_head

                tail = head
                head = current
        
        if tail:
            tail.next = head

        return new_head if new_head else head
