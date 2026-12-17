# 3872. Longest Arithmetic Sequence After Changing At Most One Element (Medium)

https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/

Overwrite at most one number with anything you like, then return the longest contiguous run with a constant step.

- brute force: try every index with every useful value and rescan, O(n^2) at best
- key idea: precompute left[i] (longest arithmetic run ending at i) and right[i] (starting at i)
- changing nums[i] can just tack it onto one side: left[i-1] + 1 or right[i+1] + 1
- or it can bridge both sides: the step has to be (nums[i+1] - nums[i-1]) / 2, so the gap must be even
- with that step, add left[i-1] - 1 if the left run uses the same step, same for right[i+1] - 1
- gotcha: any two elements are always arithmetic, so runs start at length 2, not 1
- gotcha: the odd gap case still gets covered by the one-side extension
- pretty much the same shape as yesterday's non-decreasing one, just with the step check
- checked against a brute force over small arrays

O(n) time, O(n) space.
