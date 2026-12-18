# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    """
    Leetcode 129: Sum Root to Leaf Numbers
    """

    path: int
    sum_of_all: int

    def sumNumbers(self, root: TreeNode | None) -> int:
        self.path, self.sum_of_all = 0,0

        self.backTrack(root)

        return self.sum_of_all

    def backTrack(self, root: TreeNode | None):
        prev_path = self.path
        self.path = self.path * 10 + root.val

        if not root.left and not root.right:
            # leaf, store result
            self.sum_of_all += self.path
        else:
            if root.left:
                self.backTrack(root.left)

            if root.right:
                self.backTrack(root.right)

        # back track
        self.path = prev_path