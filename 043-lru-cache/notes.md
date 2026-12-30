# 43. LRU Cache (Medium)

https://leetcode.com/problems/lru-cache/

Build a fixed size key/value cache that throws out the least recently used key when it gets too big.

- brute force: list of (key, value) in order of use, every get/put scans it, O(n) per call
- need two things at once: find a key fast (dict) and move it to the "newest" end fast (doubly linked list)
- dict maps key -> node, so removing a node from the middle is just rewiring its two neighbours
- dummy head and tail so there are no None checks when the list is empty or has one node
- the node has to store its key too, otherwise I can't delete it from the dict when evicting
- put on an existing key counts as a use, and must not evict anything
- `OrderedDict` with `move_to_end` and `popitem(last=False)` does the same in a few lines, but
  the linked list is the point of the question

O(1) time for get and put, O(capacity) space.
