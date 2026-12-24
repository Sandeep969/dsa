# https://leetcode.com/problems/reorder-list/
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return

        # slow stops at the end of the first half
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # cut the list and reverse the second half
        cur, slow.next = slow.next, None
        prev = None
        while cur:
            cur.next, prev, cur = prev, cur, cur.next

        # weave them together, second half is never longer
        a, b = head, prev
        while b:
            a_next, b_next = a.next, b.next
            a.next = b
            b.next = a_next
            a, b = a_next, b_next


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


def reorder(vals):
    head = build(vals)
    Solution().reorderList(head)
    return to_list(head)


def brute(vals):
    vals, out = list(vals), []
    while vals:
        out.append(vals.pop(0))
        if vals:
            out.append(vals.pop())
    return out


if __name__ == "__main__":
    assert reorder([1, 2, 3, 4]) == [1, 4, 2, 3]
    assert reorder([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]
    assert reorder([]) == []
    assert reorder([1]) == [1]
    assert reorder([1, 2]) == [1, 2]
    assert reorder([1, 2, 3]) == [1, 3, 2]
    assert reorder([7, 7, 7, 7]) == [7, 7, 7, 7]
    for n in range(30):
        assert reorder(range(n)) == brute(range(n)), n
    print("ok")
