# https://leetcode.com/problems/reverse-linked-list/
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        while head:
            head.next, prev, head = prev, head, head.next
        return prev

    def reverseRec(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        new_head = self.reverseRec(head.next)
        head.next.next = head
        head.next = None
        return new_head


def build(vals: List[int]) -> Optional[ListNode]:
    head = None
    for v in reversed(vals):
        head = ListNode(v, head)
    return head


def to_list(head: Optional[ListNode]) -> List[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.reverseList(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(s.reverseList(build([1, 2]))) == [2, 1]
    assert to_list(s.reverseList(build([]))) == []
    assert to_list(s.reverseList(build([7]))) == [7]
    assert to_list(s.reverseList(build([3, 3, -1]))) == [-1, 3, 3]
    assert to_list(s.reverseRec(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(s.reverseRec(build([]))) == []
    assert to_list(s.reverseRec(build(list(range(100))))) == list(range(99, -1, -1))
    print("ok")
