# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque


class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # BFS, push right first. First value on the level should be added to result
        # Need to BFS because we need to add every node's children

        q = deque([root])
        res = []
        while q:
            level_size = len(q)
            right = None
            for _ in range(level_size):
                node = q.popleft()
                if node:
                    q.append(node.left)
                    q.append(node.right)
                    right = node.val
            if right is not None:
                res.append(right)

        return res 

                    