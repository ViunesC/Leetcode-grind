# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:    
    """
    Leetcode 86: Partition List
    """

    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        if not head:
            return head

        prev, pivot = ListNode(-201, head), head

        while pivot and pivot.val < x:
            pivot = pivot.next
            prev = prev.next

        if not pivot:
            # all values are smaller than x
            return head

        p = pivot
        q = prev

        while p.next:
            if p.next.val >= x:
                p = p.next
            else:
                # detach from list
                tmp = p.next.next

                # head-insert the node
                p.next.next = q.next
                q.next = p.next

                p.next = tmp
                q = q.next

        if prev.val == -201:
            # insert at head
            return prev.next
        else:
            return head