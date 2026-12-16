# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
import random
from itertools import product
from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        # left[i]: run ending at i, right[i]: run starting at i
        left, right = [1] * n, [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        best = max(left)
        for i in range(n):
            # replace nums[i]: extend the run on either side by one
            if i > 0:
                best = max(best, left[i - 1] + 1)
            if i < n - 1:
                best = max(best, right[i + 1] + 1)
            # or glue both sides together if they fit around a middle value
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                best = max(best, left[i - 1] + 1 + right[i + 1])
        return best


def brute(nums):
    n = len(nums)
    vals = sorted(set(nums))
    best = 0
    for i, v in product(range(n), vals):
        a = nums[:]
        a[i] = v
        run = 1
        best = max(best, 1)
        for j in range(1, n):
            run = run + 1 if a[j - 1] <= a[j] else 1
            best = max(best, run)
    return best


if __name__ == "__main__":
    s = Solution()
    assert s.longestSubarray([1, 2, 3, 1, 2]) == 4
    assert s.longestSubarray([2, 2, 2, 2, 2]) == 5
    assert s.longestSubarray([7]) == 1
    assert s.longestSubarray([5, 1]) == 2
    assert s.longestSubarray([1, 2, 0, 3, 4]) == 5
    assert s.longestSubarray([5, 4, 3, 2, 1]) == 2
    assert s.longestSubarray([1, 5, 2, 3]) == 4
    for _ in range(500):
        nums = [random.randint(-3, 3) for _ in range(random.randint(1, 8))]
        assert s.longestSubarray(nums) == brute(nums), nums
    print("ok")
