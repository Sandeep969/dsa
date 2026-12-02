# 17. Longest Repeating Character Replacement (Medium)

https://leetcode.com/problems/longest-repeating-character-replacement/

Find the longest substring you can turn into one repeated letter by changing at most k characters.

- brute force: for every start, grow the end and check window size minus most common count <= k, O(n^2)
- key idea: sliding window, a window is valid when length - max letter count <= k
- keep letter counts in the window, when it goes invalid slide left by one instead of shrinking fully
- gotcha: top (max count) never has to decrease, the answer only grows when a bigger top shows up, so a stale value is harmless
- since the window never shrinks, the answer is just len(s) - left at the end

O(n) time, O(26) space.
