from collections import deque
from typing import Optional


# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class Solution:
    """
    Leetcode 133: Clone Graph
    """

    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return node

        new_nodes = [Node(i+1) for i in range(100)]
        visited = {node.val}

        q = deque([node])
        while q:
            curr = q.pop()

            for adj_node in curr.neighbors:
                # add this adjacency relation on new node
                new_nodes[curr.val - 1].neighbors.append(new_nodes[adj_node.val - 1])

                # if not visited, add this node to queue
                if adj_node.val not in visited:
                    q.appendleft(adj_node)
                    visited.add(adj_node.val)

        return new_nodes[0]