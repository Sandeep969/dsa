# 1202. Smallest String With Swaps (Medium)

https://leetcode.com/problems/smallest-string-with-swaps/

Given index pairs you can swap as often as you like, build the smallest string possible.

- brute force: bfs over every string reachable by swaps and take the min, exponential
- key idea: swaps are transitive, so any indices in the same connected component can be arranged in any order
- union find over the pairs, group indices by root
- in each group sort the letters and place them on the group's indices in increasing order
- gotcha: pairs can repeat or be [i, i], union find handles both without special cases
- gotcha: building groups by looping i in order means index lists are already sorted

O(n log n + m * a(n)) time, O(n) space.
