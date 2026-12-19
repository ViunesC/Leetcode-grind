# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:
    """
    Leetcode 173: Binary Search Tree Iterator
    """

    def __init__(self, root: TreeNode | None):
        self.nodes = []

        while root:
            self.nodes.append(root)
            root = root.left
        

    def next(self) -> int:
        node = self.nodes.pop()
        p = node.right
        while p:
            self.nodes.append(p)
            p = p.left

        return node.val


    def hasNext(self) -> bool:
        return len(self.nodes) > 0
        


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()