# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    """
    Leetcode 114: Flatten Binary Tree to Linked List
    """

    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        if not root:
            return
        
        self.path = []
        self.flattenUtil(root)

        for i in range(len(self.path)-1):
            self.path[i].right = self.path[i+1]
            self.path[i].left = None

        self.path[-1].right = None
        self.path[-1].left = None

    def flattenUtil(self, root: TreeNode | None) -> None:
        if not root:
            return

        self.path.append(root)

        self.flattenUtil(root.left)
        self.flattenUtil(root.right)