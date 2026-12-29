class Solution:
    def reverseKGroup(self, head, k):
        dummy = ListNode(0)
        dummy.next = head

        prev = dummy

        while True:
            kth = prev

            for i in range(k):
                kth = kth.next

                if kth is None:
                    return dummy.next

            next_group = kth.next

            curr = prev.next
            previous = next_group

            while curr != next_group:
                temp = curr.next
                curr.next = previous
                previous = curr
                curr = temp

            temp = prev.next
            prev.next = kth
            prev = temp