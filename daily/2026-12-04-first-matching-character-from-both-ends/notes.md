# 3884. First Matching Character From Both Ends (Easy)

https://leetcode.com/problems/first-matching-character-from-both-ends/

Walk in from both ends of a string and return the first index whose character equals the one mirrored across the middle, or -1.

- brute force: that is already the simplest version, check i = 0, 1, 2, ... and stop at the first match
- key idea: the mirror of index i is n - i - 1, so compare s[i] with s[n - i - 1]
- the first match is the smallest i, so a plain forward loop finds it and returns right away
- gotcha: the middle index of an odd length string always matches itself, so it is a valid answer if nothing earlier matches
- gotcha: no need for two pointers, the index you return is the left one

O(n) time, O(1) space.
