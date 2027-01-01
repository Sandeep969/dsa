# 45. Reverse Nodes in k-Group (Hard)

https://leetcode.com/problems/reverse-nodes-in-k-group/

Reverse a linked list in chunks of k nodes, leaving a short last chunk as it is.

- brute force: copy values to an array, reverse slices, rebuild. easy but O(n) extra space
- in place: walk k nodes ahead first. if the list runs out, stop, that chunk stays untouched
- otherwise do a normal list reversal on just that chunk
- start `prev` at the node after the chunk instead of None, then the new tail is already linked
  to the rest of the list
- the old first node becomes the tail, so it's the `before` node for the next chunk
- dummy node saves special casing the head
- gotcha: in the tuple assignment `cur.next` has to be assigned before `cur` changes

O(n) time (each node is visited twice), O(1) space.
