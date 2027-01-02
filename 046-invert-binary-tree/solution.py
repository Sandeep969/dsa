# https://leetcode.com/problems/invert-binary-tree/
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root


def build(vals):
    # leetcode level order, None for missing children
    if not vals:
        return None
    it = iter(vals)
    root = TreeNode(next(it))
    q = deque([root])
    while q:
        node = q.popleft()
        for side in ("left", "right"):
            v = next(it, None)
            if v is not None:
                child = TreeNode(v)
                setattr(node, side, child)
                q.append(child)
    return root


def to_list(root):
    out, q = [], deque([root])
    while q:
        node = q.popleft()
        out.append(node.val if node else None)
        if node:
            q += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    def run(vals):
        return to_list(Solution().invertTree(build(vals)))

    assert run([4, 2, 7, 1, 3, 6, 9]) == [4, 7, 2, 9, 6, 3, 1]
    assert run([2, 1, 3]) == [2, 3, 1]
    assert run([]) == []
    assert run([1]) == [1]
    assert run([1, 2]) == [1, None, 2]  # only child switches sides
    assert run([1, 2, None, 3]) == [1, None, 2, None, 3]
    assert run(run([5, 3, 8, None, 4, 7])) == [5, 3, 8, None, 4, 7]  # twice = original
    print("ok")
