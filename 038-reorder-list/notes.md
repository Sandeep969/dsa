# 38. Reorder List (Medium)

https://leetcode.com/problems/reorder-list/

Rearrange a linked list in place so it goes first, last, second, second last, and so on.

- brute force: put all nodes in an array and rewire with two pointers from both ends, O(n) extra space
- better: it's three easy list problems glued together
  - find the middle with slow/fast pointers
  - reverse the second half
  - merge the two halves by taking one node from each in turn
- start fast at `head.next` so slow ends on the last node of the first half, for odd length the
  first half gets the extra node
- gotcha: set `slow.next = None` before merging or the list ends up with a cycle
- save both next pointers before rewiring in the merge step

O(n) time, O(1) space.
