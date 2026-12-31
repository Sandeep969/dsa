# 1791. Find Center of Star Graph (Easy)

https://leetcode.com/problems/find-center-of-star-graph/

One node is connected to all the others and there are no other edges. Find that node.

- brute force: count the degree of every node, the center has degree n - 1, O(n) time and space
- but the center shows up in every single edge, so two edges are enough
- take the first edge, whichever end also appears in the second edge is the answer
- the two edges can't share both ends since there are no duplicate edges
- n >= 3 means there are always at least two edges, no special case needed
- edges are undirected, so the center can be on either side of the pair

O(1) time, O(1) space.
