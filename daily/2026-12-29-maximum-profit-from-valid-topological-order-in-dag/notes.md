# 3530. Maximum Profit from Valid Topological Order in DAG (Hard)

https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/

Order the nodes of a DAG so that the sum of score * position is as big as possible.

- brute force: try every topological order, n! when there are no edges
- greedy (always take the smallest available score) fails, a small node can be hiding a big one behind it
- n <= 22 hints at bitmask dp: state = set of nodes already placed, the next position is just its size + 1
- node i can go next if all its prerequisites are in the mask
- plain version is about 2^22 * 22 steps with no edges, too slow in python
- trick: if i has a smaller score than j, its prerequisites are a subset of j's, and it unlocks
  everything j unlocks, then swapping i in front of j never hurts. so add i as a prerequisite of j
- with no edges this turns into one sorted chain, and in general far fewer masks are reachable
- gotcha: break score ties by index, otherwise two equal nodes would wait for each other
- checked against a brute force on small random dags

O(2^n * n) time worst case, O(2^n) space, much less in practice.
