# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    """
    Leetcode 100: Same Tree
    """
        
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        #  1    1
        # 2 3  N 3
        # N N  N  N
        if not p and not q:
            return True
        elif (p and not q) or (not p and q):
            return False

        return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)