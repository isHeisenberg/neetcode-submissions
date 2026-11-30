class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head
        #           s
        # [0, 1, 2, 3 None | 4, 5, 6, None]
        #                    c     

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        prev = None
        curr = slow.next
        slow.next = None

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # solo per chiarezza
        first = head
        second = prev

        # modifica IN-PLACE!
        # devo tenermi il riferimento ai nodi dopo
        # altrimenti sovrascrivo dei nodi!
        while second:
            firstNext = first.next
            first.next = second
            secondNext = second.next
            second.next = firstNext
            first = firstNext
            second = secondNext



