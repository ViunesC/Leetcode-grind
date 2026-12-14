# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    """
    Leetcode 61: Rotate List
    """

    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            return head

        # two pointers with dummy node
        slow, fast = head, head

        length = 0
        p = head
        while p:
            length += 1
            p = p.next

        k = k % length

        if k == 0:
            return head

        for _ in range(k):
            slow = ListNode(-101, slow)

        while fast.next:
            fast = fast.next
            slow = slow.next

        newHead = slow.next
        fast.next = head
        slow.next = None

        return newHead


if __name__ == "__main__":
    sol = Solution()
    nL = sol.rotateRight(ListNode(1, ListNode(2, None)), 2)

    p = nL
    while p:
        print(p.val)
        p = p.next