"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        node_map = {} # Map original nodes to cloned ones
        curr = head
        curr_cloned = dummy_cloned = Node(0)
        
        while curr:
            cloned = Node(curr.val)
            node_map[curr] = cloned

            curr_cloned.next = cloned
            curr_cloned = cloned
            curr = curr.next

        # Check randoms
        curr = head
        curr_cloned = dummy_cloned.next

        while curr:
            cloned_random = node_map[curr.random] if curr.random else None
            curr_cloned.random = cloned_random
            curr = curr.next
            curr_cloned = curr_cloned.next

        return dummy_cloned.next