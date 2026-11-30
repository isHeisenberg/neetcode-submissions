# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        curr = dummy

        for _ in range(n):
            curr = curr.next

        prev = dummy
        while curr.next:
            prev = prev.next
            curr = curr.next
        
        delete = prev.next
        prev.next = delete.next

        return dummy.next

