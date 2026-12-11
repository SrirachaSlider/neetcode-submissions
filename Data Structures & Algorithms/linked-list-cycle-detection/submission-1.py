# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        singleStep = head
        doubleStep = head
        while doubleStep and doubleStep.next:
            singleStep = singleStep.next
            doubleStep = doubleStep.next.next
            if singleStep == doubleStep:
                return True
        return False