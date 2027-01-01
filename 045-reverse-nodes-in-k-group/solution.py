# https://leetcode.com/problems/reverse-nodes-in-k-group/
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        before = dummy  # last node of the part that's already done
        while True:
            end = before
            for _ in range(k):
                end = end.next
                if not end:
                    return dummy.next

            first, after = before.next, end.next
            # starting prev at `after` hooks the group's new tail to the rest
            prev, cur = after, first
            while cur is not after:
                cur.next, prev, cur = prev, cur, cur.next
            before.next = end
            before = first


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


def brute(vals, k):
    out = []
    for i in range(0, len(vals), k):
        group = vals[i:i + k]
        out += group[::-1] if len(group) == k else group
    return out


if __name__ == "__main__":
    import random

    def run(vals, k):
        return to_list(Solution().reverseKGroup(build(vals), k))

    assert run([1, 2, 3, 4, 5], 2) == [2, 1, 4, 3, 5]
    assert run([1, 2, 3, 4, 5], 3) == [3, 2, 1, 4, 5]
    assert run([1, 2, 3, 4], 4) == [4, 3, 2, 1]
    assert run([1, 2, 3], 1) == [1, 2, 3]
    assert run([1, 2], 3) == [1, 2]  # too short, untouched
    assert run([7], 1) == [7]
    assert run([], 2) == []

    random.seed(1)
    for _ in range(300):
        vals = [random.randint(0, 9) for _ in range(random.randint(0, 12))]
        k = random.randint(1, 5)
        assert run(vals, k) == brute(vals, k), (vals, k)
    print("ok")
