from collections import deque


# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next

class Solution:
    """
    Leetcode 117: Populating Next Right Pointers in Each Node II
    """

    def connect(self, root: 'Node') -> 'Node':
        if not root:
            return root

        que = deque([root])

        # level-order traversal
        while que:
            prev = None
            for _ in range(len(que)):
                curr = que.popleft()

                if prev:
                    prev.next = curr

                if curr.left:
                    que.append(curr.left)

                if curr.right:
                    que.append(curr.right)

                prev = curr

        return root