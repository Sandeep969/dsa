# 18. Permutation in String (Medium)

https://leetcode.com/problems/permutation-in-string/

Check if some rearrangement of s1 shows up as a contiguous chunk of s2.

- brute force: generate every permutation of s1 and search s2 for each, factorial blowup
- key idea: a permutation is just the same letter counts, so slide a window of len(s1) over s2
- keep two count arrays of size 26, add the new char, drop the one falling out the left
- compare the arrays each step, 26 work per step so still linear
- gotcha: if s1 is longer than s2 bail out early
- could track a "matches" counter to avoid the 26 compare but not worth it here

O(26 * n) time, O(1) space.
