# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
import random
from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        # left[i]: longest arithmetic run ending at i, right[i]: starting at i
        left = [1] * n
        right = [1] * n
        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
        for i in range(n - 2, -1, -1):
            if i <= n - 3 and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        best = max(left)
        for i in range(n):
            # change nums[i] to extend a run on one side
            if i > 0:
                best = max(best, left[i - 1] + 1)
            if i < n - 1:
                best = max(best, right[i + 1] + 1)
            # change nums[i] to bridge both sides
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                cur = 3
                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    cur += left[i - 1] - 1
                if i <= n - 3 and nums[i + 2] - nums[i + 1] == d:
                    cur += right[i + 1] - 1
                best = max(best, cur)
        return min(best, n)


def longest_run(a):
    best = cur = 2
    for i in range(2, len(a)):
        cur = cur + 1 if a[i] - a[i - 1] == a[i - 1] - a[i - 2] else 2
        best = max(best, cur)
    return best


def brute(nums):
    best = longest_run(nums)
    for i in range(len(nums)):
        for v in range(-20, 31):
            b = nums[:]
            b[i] = v
            best = max(best, longest_run(b))
    return best


if __name__ == "__main__":
    s = Solution()
    assert s.longestArithmetic([9, 7, 5, 10, 1]) == 5
    assert s.longestArithmetic([1, 2, 6, 7]) == 3
    assert s.longestArithmetic([1, 2, 3, 4]) == 4
    assert s.longestArithmetic([5, 5, 5, 5, 5]) == 5
    assert s.longestArithmetic([1, 3, 2, 7]) == 4
    assert s.longestArithmetic([100, 2, 3, 4, 5]) == 5
    assert s.longestArithmetic([1, 2, 3, 4, 100]) == 5
    assert s.longestArithmetic([1, 2, 4, 5, 6]) == 4
    for _ in range(500):
        nums = [random.randint(1, 6) for _ in range(random.randint(4, 8))]
        assert s.longestArithmetic(nums) == brute(nums), nums
    print("ok")
