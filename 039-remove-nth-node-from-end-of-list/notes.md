# 39. Remove Nth Node From End of List (Medium)

https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Delete the nth node counting from the tail and return the head.

- simple way: walk once to get the length, walk again to node `length - n` and unlink it. two passes, still O(n)
- one pass: move `fast` n nodes ahead, then move both until `fast` runs off the end
- start `slow` at a dummy node before head, so it stops one node before the one to remove
- the dummy also handles removing the head itself (n == length), no special case needed
- n is always valid here, otherwise the first loop would need a None check

O(n) time, O(1) space.
