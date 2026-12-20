# 2104. Sum of Subarray Ranges (Medium)

https://leetcode.com/problems/sum-of-subarray-ranges/

Add up max minus min over every subarray of nums.

- brute force: fix the start, extend the end while tracking running max and min, O(n^2), actually passes at n = 1000
- key idea: split it into (sum of all subarray maxes) - (sum of all subarray mins)
- each element counts as the max in (i - left) * (right - i) subarrays, where left/right are the nearest bigger elements
- same trick for mins with nearest smaller, basically sum of subarray minimums done twice
- monotonic stack finds both bounds in one pass, pop index m when i beats it, its left bound is the new top
- gotcha: ties, pop only on strictly worse so each subarray gets exactly one owner and nothing is double counted
- running i up to n flushes whatever is left on the stack
- checked against the O(n^2) brute force on random arrays with lots of duplicates

O(n) time, O(n) space.
