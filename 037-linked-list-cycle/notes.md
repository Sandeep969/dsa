# 37. Linked List Cycle (Easy)

https://leetcode.com/problems/linked-list-cycle/

Tell whether following next pointers from the head ever loops back to a node already visited.

- brute force: keep a set of visited nodes, seeing one twice means a cycle. O(n) time but O(n) space
- better: slow moves 1 step, fast moves 2. no cycle means fast falls off the end
- with a cycle, once both are inside it the gap shrinks by 1 every step, so fast can't jump over slow
- compare nodes with `is`, not values, duplicates are allowed
- check after moving, both start at head so checking first would always say true
- `while fast and fast.next` handles the empty list and a single node

O(n) time, O(1) space.
