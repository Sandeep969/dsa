# 2097. Valid Arrangement of Pairs (Hard)

https://leetcode.com/problems/valid-arrangement-of-pairs/

Reorder a list of [start, end] pairs so each pair starts where the previous one ended, using every pair once.

- brute force: try every permutation and check the chain, O(n! * n), dead on arrival
- key idea: each pair is a directed edge, so a valid arrangement is exactly an eulerian path
- pick the start node: the one with out degree minus in degree == 1, otherwise the graph is a cycle and any node with an outgoing edge works
- then hierholzer: walk greedily popping edges, and when a node is stuck push it onto the output and back up
- the output comes out reversed, flip it and read consecutive nodes as the pairs
- gotcha: do it iteratively, n goes up to 1e5 and recursion dies
- gotcha: pop edges off the adjacency list as you use them so each is walked once
- gotcha: node labels are up to 1e9, so dicts not arrays

O(n) time over nodes and edges, O(n) space.
