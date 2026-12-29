import heapq

class Solution:
    def mergeKLists(self, lists):
        heap = []
        count = 0

        for node in lists:
            if node:
                heapq.heappush(heap, (node.val, count, node))
                count += 1

        dummy = ListNode(0)
        curr = dummy

        while heap:
            val, _, node = heapq.heappop(heap)

            curr.next = node
            curr = curr.next

            if node.next:
                heapq.heappush(heap, (node.next.val, count, node.next))
                count += 1

        curr.next = None
        return dummy.next