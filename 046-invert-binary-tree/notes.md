# 46. Invert Binary Tree (Easy)

https://leetcode.com/problems/invert-binary-tree/

Mirror a binary tree, so left and right are swapped at every node.

- brute force: build a whole new mirrored tree, works but wastes O(n) extra nodes
- better: swap the two children in place at each node and recurse into both
- empty node is the base case, just return None
- gotcha: if you assign `root.left` first and then use it for `root.right`, the old left is gone.
  tuple assignment evaluates both calls before assigning
- bfs with a queue works too, handy if the tree is deep enough to hit the recursion limit

O(n) time, O(h) space for the call stack (h = height, n in the worst case).
