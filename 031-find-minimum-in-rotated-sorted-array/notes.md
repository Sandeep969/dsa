# 31. Find Minimum in Rotated Sorted Array (Medium)

https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

A sorted array of unique values got rotated some number of times, find the smallest value in O(log n).

- brute force: just take min(nums), O(n), but the problem wants log n
- key idea: compare nums[mid] with nums[hi], not nums[lo]
- if nums[mid] > nums[hi] the drop is somewhere after mid, so `lo = mid + 1`
- otherwise mid..hi is sorted and mid could be the min, so `hi = mid`
- loop while lo < hi and the answer ends up at nums[lo]
- gotcha: comparing with nums[lo] breaks on an unrotated array, nums[hi] handles both cases
- gotcha: values are unique here, the version with duplicates (154) needs `hi -= 1` on ties

O(log n) time, O(1) space.
