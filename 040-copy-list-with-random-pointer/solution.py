# https://leetcode.com/problems/copy-list-with-random-pointer/
from typing import Optional


class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        if not head:
            return None

        # put each copy right after its original: a -> a' -> b -> b'
        cur = head
        while cur:
            cur.next = Node(cur.val, cur.next)
            cur = cur.next.next

        cur = head
        while cur:
            if cur.random:
                cur.next.random = cur.random.next
            cur = cur.next.next

        # unzip the two lists, original goes back to how it was
        new_head = head.next
        cur = head
        while cur:
            copy = cur.next
            cur.next = copy.next
            if copy.next:
                copy.next = copy.next.next
            cur = cur.next
        return new_head


def build(pairs):
    nodes = [Node(v) for v, _ in pairs]
    for i, (_, r) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        if r is not None:
            nodes[i].random = nodes[r]
    return nodes[0] if nodes else None


def walk(head):
    out = []
    while head:
        out.append(head)
        head = head.next
    return out


def dump(head):
    nodes = walk(head)
    idx = {n: i for i, n in enumerate(nodes)}
    return [[n.val, idx[n.random] if n.random else None] for n in nodes]


def check(pairs):
    head = build(pairs)
    before = walk(head)
    copy = Solution().copyRandomList(head)
    assert walk(head) == before and dump(head) == pairs  # original untouched
    assert not set(before) & set(walk(copy))  # no shared nodes
    return dump(copy) == pairs


if __name__ == "__main__":
    assert check([[7, None], [13, 0], [11, 4], [10, 2], [1, 0]])
    assert check([[1, 1], [2, 1]])
    assert check([[3, None], [3, 0], [3, None]])  # same values, so can't match by val
    assert check([])
    assert check([[5, None]])
    assert check([[5, 0]])  # points to itself
    assert check([[1, 2], [2, 2], [3, 0]])
    print("ok")
