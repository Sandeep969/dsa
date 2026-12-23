# https://leetcode.com/problems/linked-list-cycle/
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False


def build(vals: List[int], pos: int) -> Optional[ListNode]:
    # pos = index the tail links back to, -1 for no cycle
    nodes = [ListNode(v) for v in vals]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


if __name__ == "__main__":
    s = Solution()
    assert s.hasCycle(build([3, 2, 0, -4], 1)) is True
    assert s.hasCycle(build([1, 2], 0)) is True
    assert s.hasCycle(build([1], -1)) is False
    assert s.hasCycle(build([], -1)) is False
    assert s.hasCycle(build([1], 0)) is True             # node pointing at itself
    assert s.hasCycle(build([1, 1, 1, 1], -1)) is False  # equal values, no cycle
    # every tail position for small sizes
    for n in range(1, 12):
        for pos in range(-1, n):
            assert s.hasCycle(build(list(range(n)), pos)) == (pos >= 0)
    print("ok")
