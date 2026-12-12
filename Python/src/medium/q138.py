# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    """
    Leetcode 138: Copy List with Random Pointer
    """

    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        bijection = {None:None}

        p = head
        while p:
            # create copied nodes and bijections
            bijection[p] = Node(p.val, None, None)
            p = p.next

        p = head
        while p:
            # create link for copied nodes
            bijection[p].next = bijection[p.next]
            bijection[p].random = bijection[p.random]
            p = p.next

        return bijection[head]