# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    """
    Leetcode 92: Reverse Linked List II
    """

    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        # empty list handling
        if not head:
            return None

        # dummy node
        dummy = ListNode(0, head)

        # move prev to left of left
        prev = dummy
        for _ in range(left-1):
            prev = prev.next

        # for # of link times, head-insert temp to the next of prev
        curr = prev.next # left
        for _ in range(right - left):
            # detach temp
            temp = curr.next
            curr.next = temp.next

            # insert temp
            temp.next = prev.next
            prev.next = temp

            # next iteration we move on to insert curr.next, we do not move curr

        # return head
        return dummy.next