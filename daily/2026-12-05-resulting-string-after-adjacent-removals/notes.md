# 3561. Resulting String After Adjacent Removals (Medium)

https://leetcode.com/problems/resulting-string-after-adjacent-removals/

Keep deleting neighboring letters that are next to each other in the alphabet (z and a count too) until nothing is left to delete.

- brute force: scan for an adjacent pair that works, cut it out, repeat until a full scan finds nothing, O(n^2) or worse
- key idea: a stack works because removals never depend on what is to the right yet
- for each char, if it pairs with the stack top, pop; otherwise push
- circular check: (a - b) % 26 is 1 or 25 means the two letters are neighbors
- gotcha: the removal order does not change the final string, so scanning left to right is enough
- gotcha: 'a' and 'z' pair up, that is what the % 26 handles

O(n) time, O(n) space for the stack.
