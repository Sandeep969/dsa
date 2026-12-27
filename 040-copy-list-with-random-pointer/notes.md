# 40. Copy List with Random Pointer (Medium)

https://leetcode.com/problems/copy-list-with-random-pointer/

Deep copy a linked list where every node also has a pointer to some random node (or null).

- easy way: dict of old node -> new node, one pass to create, one pass to wire next and random. O(n) extra space
- the problem is only that random can point to a node that isn't copied yet
- to drop the dict, insert each copy right after its original: a -> a' -> b -> b'
- then the copy of any node x is just `x.next`, so `cur.next.random = cur.random.next`
- last pass splits the two lists and puts the original back
- gotcha: don't split while setting randoms, a random can point backwards and that link would be gone
- gotcha: random can be null, and the last copy has no next
- values can repeat so never look nodes up by val

O(n) time, O(1) extra space.
