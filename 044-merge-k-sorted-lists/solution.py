# https://leetcode.com/problems/merge-k-sorted-lists/
import heapq
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # index i breaks ties, ListNode itself can't be compared
        heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
        heapq.heapify(heap)

        dummy = tail = ListNode()
        while heap:
            _, i, node = heap[0]
            tail.next = node
            tail = node
            if node.next:
                heapq.heapreplace(heap, (node.next.val, i, node.next))
            else:
                heapq.heappop(heap)
        return dummy.next


def build(vals):
    dummy = tail = ListNode()
    for v in vals:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    import random

    def run(lists):
        return to_list(Solution().mergeKLists([build(x) for x in lists]))

    assert run([[1, 4, 5], [1, 3, 4], [2, 6]]) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert run([]) == []
    assert run([[]]) == []
    assert run([[], [1], []]) == [1]
    assert run([[2, 2], [2], [2, 2]]) == [2] * 5  # all ties
    assert run([[-3, -1], [-2, 0]]) == [-3, -2, -1, 0]

    random.seed(1)
    for _ in range(300):
        lists = [sorted(random.randint(-5, 5) for _ in range(random.randint(0, 5)))
                 for _ in range(random.randint(0, 5))]
        assert run(lists) == sorted(v for x in lists for v in x), lists
    print("ok")
