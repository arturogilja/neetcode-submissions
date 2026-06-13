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
        node_map = {None: None} # Map original nodes to cloned ones
        curr = head
        
        while curr:
            cloned = Node(curr.val)
            node_map[curr] = cloned
            curr = curr.next

        curr = head

        while curr:
            cloned = node_map[curr]
            cloned.next = node_map[curr.next]
            cloned.random = node_map[curr.random]
            curr = curr.next

        return node_map[head]