# 3983. Subsequence After One Replacement (Medium)

https://leetcode.com/problems/subsequence-after-one-replacement/

You get one free swap of a single character in s to any letter, decide whether s can end up a subsequence of t.

- brute force: try all 26 letters at all n positions and run a subsequence check each time, O(26 * n * m)
- key idea: the replaced character can be anything, so it does not need a matching letter in t, only a free slot
- so precompute pre[i], how much of t a greedy left to right match of s[:i] eats, and suf[i], the furthest right start where s[i:] still fits
- replacing s[i] works when pre[i] < suf[i+1], the prefix eats pre[i] chars, the wildcard takes the next one, the rest fits after it
- greedy is safe on both ends, matching as early as possible on the left and as late as possible on the right leaves the most room in the middle
- gotcha: at most one replacement, so an s that is already a subsequence is a yes on its own
- gotcha: the best index to replace is not always where the greedy match first gets stuck, so check every i
- gotcha: mark a prefix or suffix that cannot be matched at all with a sentinel, otherwise it silently compares as valid

O(n + m) time, O(n) space for the two arrays.
