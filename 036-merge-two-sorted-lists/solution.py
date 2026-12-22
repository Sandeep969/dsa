# https://leetcode.com/problems/merge-two-sorted-lists/
import random
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = tail = ListNode()
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next, list1 = list1, list1.next
            else:
                tail.next, list2 = list2, list2.next
            tail = tail.next
        tail.next = list1 or list2
        return dummy.next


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


def merge(a, b):
    return to_list(Solution().mergeTwoLists(build(a), build(b)))


if __name__ == "__main__":
    assert merge([1, 2, 4], [1, 3, 4]) == [1, 1, 2, 3, 4, 4]
    assert merge([], []) == []
    assert merge([], [0]) == [0]
    assert merge([5], [1, 2, 4]) == [1, 2, 4, 5]
    assert merge([-3, -1], [-2, 7, 9]) == [-3, -2, -1, 7, 9]
    assert merge([2, 2], [2]) == [2, 2, 2]
    for _ in range(300):
        a = sorted(random.choices(range(-5, 6), k=random.randint(0, 8)))
        b = sorted(random.choices(range(-5, 6), k=random.randint(0, 8)))
        assert merge(a, b) == sorted(a + b)
    print("ok")
