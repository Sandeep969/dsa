# 2256. Minimum Average Difference (Medium)

https://leetcode.com/problems/minimum-average-difference/

For every split point, compare the floored average of the prefix with the floored average of the rest, and return the index where that gap is smallest.

- brute force: for each i sum the prefix and the suffix from scratch, O(n^2) and too slow at 1e5
- key idea: one prefix sum running left to right, the suffix sum is just total minus prefix
- so each index costs two integer divisions and the whole thing is a single pass
- gotcha: the last index has an empty suffix, the problem defines that average as 0, not a division by zero
- gotcha: averages are floored before subtracting, so you cannot compare the raw sums instead
- gotcha: ties go to the smallest index, so only replace the best on a strictly smaller difference
- values are non negative so plain // behaves, no floor versus truncation trap

O(n) time, O(1) space beyond the input.
