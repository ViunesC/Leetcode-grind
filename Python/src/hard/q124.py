# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    """
    Leetcode 124: Binary Tree Maximum Path Sum
    """

    def maxPathSum(self, root: TreeNode | None) -> int:
        self.max_sum = root.val

        self.maxPathSumUtil(root)

        return self.max_sum

    def maxPathSumUtil(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        left_sum = max(0, self.maxPathSumUtil(root.left)) # compare with 0, discard negative sum
        right_sum = max(0, self.maxPathSumUtil(root.right))

        # compare and set if current sum > max sum (with split)
        self.max_sum = max(self.max_sum, left_sum + right_sum + root.val)

        # return maximum current sum without split
        return max(left_sum, right_sum) + root.val