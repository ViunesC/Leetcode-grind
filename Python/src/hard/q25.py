# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    """
    Leetcode 25: Reverse Nodes in k-Group
    """

    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        # repeatedly do head-insertion trick until there is no
        # sufficient nodes left

        # if one node, simply return
        if not head.next:
            return head

        # check length first to determine how many times we need to do
        p = head
        length = 0
        while p:
            p = p.next
            length += 1

        # dummy
        dummy = ListNode(0, head)
        prev = dummy
        curr = prev.next

        for _ in range(length // k):
            for _ in range(k-1):
                temp = curr.next
                
                # detach temp
                curr.next = temp.next

                # head-insert temp
                temp.next = prev.next
                prev.next = temp

            prev = curr
            curr = curr.next

        return dummy.next
