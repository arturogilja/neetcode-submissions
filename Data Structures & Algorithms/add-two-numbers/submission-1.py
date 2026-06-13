# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        n1, n2 = list_to_num(l1), list_to_num(l2)
        print(f'n1: {n1}, n2: {n2}')
        return num_to_list(n1 + n2)


def list_to_num(head: ListNode) -> int:
    multiplier = 1 # Will be multiplied by 10 each pass
    num = 0
    curr = head

    while curr:
        value = curr.val * multiplier
        num += value
        curr = curr.next
        multiplier *= 10
    
    return num

def num_to_list(num: int) -> ListNode:
    curr = dummy = ListNode(0)
    if num == 0:
        return dummy
    
    while num > 0:
        digit = num % 10
        node = ListNode(digit)
        curr.next = node
        curr = node
        num = num // 10
    return dummy.next