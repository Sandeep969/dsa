# 2076. Process Restricted Friend Requests (Hard)

https://leetcode.com/problems/process-restricted-friend-requests/

Process friend requests in order, accepting one only if it doesn't end up connecting any restricted pair, even through other people.

- brute force: add the edge, rebuild components with bfs, check every restriction, undo if broken
- key idea: union find. a request merges the groups of u and v, and that's only bad if some restriction
  has one end in u's group and the other in v's group
- so for each request just scan all restrictions comparing roots, both orientations
- gotcha: if u and v already share a root the request is always accepted, no need to check
- restrictions never get violated by accepted merges, so a restricted pair can't already be in one group
- n, restrictions and requests are all up to 1000 so the scan per request is fine

O(q * r * α(n)) time, O(n) space.
