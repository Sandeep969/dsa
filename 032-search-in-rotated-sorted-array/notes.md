# 32. Search in Rotated Sorted Array (Medium)

https://leetcode.com/problems/search-in-rotated-sorted-array/

Sorted array of distinct values got rotated, find the index of a target in O(log n) or return -1.

- brute force: linear scan, O(n)
- could find the pivot first (like 31) and then binary search the right half, works but two passes
- key idea: at any mid, at least one of lo..mid or mid..hi is sorted
- if nums[lo] <= nums[mid] the left half is sorted, go left only if target sits in [nums[lo], nums[mid])
- otherwise the right half is sorted, go right only if target sits in (nums[mid], nums[hi]]
- gotcha: use <= in nums[lo] <= nums[mid], when lo == mid the left "half" is one element and still counts as sorted
- gotcha: loop is lo <= hi here since we return on an exact hit, unlike 31
- checked against nums.index on random rotations

O(log n) time, O(1) space.
