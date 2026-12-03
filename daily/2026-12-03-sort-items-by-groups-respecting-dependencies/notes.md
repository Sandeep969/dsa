# 1203. Sort Items by Groups Respecting Dependencies (Hard)

https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/

Order items so each group stays contiguous and every "must come before" rule holds, or return empty if impossible.

- brute force: try every permutation and check both rules, only works for tiny n
- key idea: two topo sorts, one on items and one on groups
- ungrouped items (-1) each get their own fresh group id so they behave like singleton groups
- an edge b -> i between different groups becomes a group edge g[b] -> g[i]
- topo sort all items, bucket them by group (order inside a bucket is still valid), then emit buckets in group topo order
- either sort hitting a cycle means no answer
- gotcha: duplicate group edges are fine with indegree counting since each one is added and removed once
- tested against brute force on random small cases since any valid order is accepted

O(n + m + E) time and space.
