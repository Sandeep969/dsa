# 16. Longest Substring Without Repeating Characters (Medium)

https://leetcode.com/problems/longest-substring-without-repeating-characters/

Find the length of the longest run of characters in a string where no character appears twice.

- brute force: check every substring for duplicates with a set, O(n^3) or O(n^2) with a running set
- key idea: sliding window, extend the right edge and move the left edge only when a repeat shows up
- keep a dict of each char's last index so the left edge can jump straight past the old copy
- gotcha: only move left forward, an old index from before the window should be ignored (last[ch] >= left check)
- the window length right - left + 1 is recorded after every step

O(n) time, O(min(n, alphabet)) space.
