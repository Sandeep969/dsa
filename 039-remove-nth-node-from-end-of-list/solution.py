# https://leetcode.com/problems/remove-nth-node-from-end-of-list/
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        slow = dummy
        fast = head
        for _ in range(n):
            fast = fast.next
        while fast:
            slow = slow.next
            fast = fast.next
        # slow is right before the node to drop
        slow.next = slow.next.next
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
    s = Solution()
    assert to_list(s.removeNthFromEnd(build([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(s.removeNthFromEnd(build([1]), 1)) == []
    assert to_list(s.removeNthFromEnd(build([1, 2]), 1)) == [1]
    assert to_list(s.removeNthFromEnd(build([1, 2]), 2)) == [2]
    assert to_list(s.removeNthFromEnd(build([1, 2, 3]), 3)) == [2, 3]
    assert to_list(s.removeNthFromEnd(build([7, 7, 7, 8]), 1)) == [7, 7, 7]
    print("ok")
