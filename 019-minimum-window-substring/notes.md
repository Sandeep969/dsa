# 19. Minimum Window Substring (Hard)

https://leetcode.com/problems/minimum-window-substring/

Find the shortest substring of s that contains every character of t, counting duplicates.

- brute force: try every start and end, check the window's counts against t, O(n^3) or so
- key idea: sliding window with a need counter, go negative when you have extra of a letter
- missing tracks how many characters of t are still uncovered, window is valid when missing is 0
- once valid, shrink from the left while the leftmost char is surplus, then record the best
- gotcha: the counter can go below zero on purpose, that is how you know a char is surplus and safe to drop
- gotcha: if t is longer than s or a letter is absent, return ""

O(n + m) time, O(k) space for the distinct characters.
