# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    """
    Leetcode 2: Add Two Numbers
    """

    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        l1_str, l2_str = [], []

        # O(m)
        p = l1
        while p:
            l1_str.append(str(p.val))
            p = p.next

        # O(n)
        p = l2
        while p:
            l2_str.append(str(p.val))
            p = p.next

        # O(m) + O(n)
        val1, val2 = int("".join(reversed(l1_str))), int("".join(reversed(l2_str)))

        val3_str = str(val1 + val2)

        # O(max(m, n))
        head = ListNode(int(val3_str[-1]))
        q = head

        for i in range(len(val3_str)-2, -1, -1):
            q.next = ListNode(int(val3_str[i]))
            q = q.next

        return head