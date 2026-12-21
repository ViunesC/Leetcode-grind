from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    """
    Leetcode 103: Binary Tree Zigzag Level Order Traversal
    """

    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []

        que = deque([root])
        results, temp = [], []
        left2right = True
        
        while que:
            temp.clear()
            for _ in range(len(que)):
                if left2right:
                    curr = que.popleft()

                    if curr.left:
                        que.append(curr.left)
                    if curr.right:
                        que.append(curr.right)
                else:
                    curr = que.pop()

                    if curr.right:
                        que.appendleft(curr.right)
                    if curr.left:
                        que.appendleft(curr.left)
                temp.append(curr.val)

            results.append(temp.copy())
            left2right = not left2right

        return results