# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    """
    Leetcode 82: Remove Duplicates from Sorted List II
    """

    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        # empty or 1
        if not head or not head.next:
            return head

        freq = [0] * 201

        # pass 1 calculate freq for each element
        p = head

        while p:
            freq[p.val + 100] += 1
            p = p.next

        # pass 2 remove duplicates by freq
        dummy = ListNode(-101, head)
        prev = dummy
        curr = head
        skip = False

        while curr:
            while curr and freq[curr.val + 100] > 1:
                skip = True
                curr = curr.next

            if skip:
                prev.next = curr
                skip = False
            else:
                prev = prev.next
                curr = curr.next

        if prev.val == -101:
            return None
        else:
            return dummy.next