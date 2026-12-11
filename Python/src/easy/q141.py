# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    """
    Leetcode 141: Linked List Cycle
    """

    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # two-pointers
        if not head:
            return False

        slow, fast = head, head

        while fast and slow:
            fast = fast.next
            if not fast:
                break
            fast = fast.next

            slow = slow.next

            if fast and fast == slow:
                return True

        return False