# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    """
    Leetcode 21: Merge Two Sorted Lists
    """

    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        head = None
        if not list1 and not list2:
            return head

        if list1 and list2 and list1.val < list2.val or not list2:
            head = list1
            list1 = list1.next
        else:
            head = list2
            list2 = list2.next

        p = head
        while list1 and list2:
            if list1.val <= list2.val:
                p.next = list1
                list1 = list1.next
            else:
                p.next = list2
                list2 = list2.next
            p = p.next

        if list1:
            p.next = list1

        if list2:
            p.next = list2

        return head