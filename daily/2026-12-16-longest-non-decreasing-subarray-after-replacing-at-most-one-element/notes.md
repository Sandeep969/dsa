# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element (Medium)

https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/

Change at most one number to anything you want and get the longest non-decreasing stretch.

- brute force: try every index, set it to every useful value, rescan, O(n^3) or so
- key idea: precompute left[i] = non-decreasing run ending at i and right[i] = run starting at i
- replacing nums[i] always lets it tack onto either neighbor run, so left[i-1] + 1 and right[i+1] + 1
- if nums[i-1] <= nums[i+1] you can pick a value in between and join both: left[i-1] + 1 + right[i+1]
- gotcha: n <= 2 is always the whole array
- gotcha: don't forget max(left) itself, the no replacement case
- brute force checks only values already in the array, which is enough since any value between neighbors works the same

O(n) time, O(n) space.
