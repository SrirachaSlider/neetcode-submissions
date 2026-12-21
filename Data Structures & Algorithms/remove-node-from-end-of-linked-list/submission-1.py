# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # my idea is to keep 2 pointers that are n spaces apart
        # and when n is the end of list fix the stuff around the first pointer
        first = head
        second = head
        prev = None
        while n > 0:
            prev = second
            second = second.next
            n -= 1
        if not second:
            return head.next
        while second:
            prev = first
            first = first.next
            second = second.next
        prev.next = first.next
        return head