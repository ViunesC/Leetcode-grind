from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    """
    Leetcode 637: Average of Levels in Binary Tree
    """

    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        que = deque([root])

        results = []
        while que:
            level_sum = 0
            i = 0

            for _ in range(len(que)):
                curr = que.pop()
                i += 1

                level_sum += curr.val

                if curr.left:
                    que.appendleft(curr.left)

                if curr.right:
                    que.appendleft(curr.right)

            results.append(level_sum / i)

        return results
            