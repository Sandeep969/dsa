# https://leetcode.com/problems/sum-of-subarray-ranges/
import random
from typing import List


class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        return self.contrib(nums, lambda a, b: a < b) - self.contrib(nums, lambda a, b: a > b)

    def contrib(self, nums, worse):
        # sum over subarrays of max (worse = <) or min (worse = >)
        # pop while the top is strictly worse, so equal values are owned by the rightmost one
        n = len(nums)
        total = 0
        stack = []
        for i in range(n + 1):
            while stack and (i == n or worse(nums[stack[-1]], nums[i])):
                m = stack.pop()
                left = stack[-1] if stack else -1
                total += nums[m] * (m - left) * (i - m)
            stack.append(i)
        return total


def brute(nums):
    res = 0
    for i in range(len(nums)):
        hi = lo = nums[i]
        for j in range(i, len(nums)):
            hi = max(hi, nums[j])
            lo = min(lo, nums[j])
            res += hi - lo
    return res


if __name__ == "__main__":
    s = Solution()
    assert s.subArrayRanges([1, 2, 3]) == 4
    assert s.subArrayRanges([1, 3, 3]) == 4
    assert s.subArrayRanges([4, -2, -3, 4, 1]) == 59
    assert s.subArrayRanges([7]) == 0
    assert s.subArrayRanges([5, 5, 5, 5]) == 0
    assert s.subArrayRanges([3, 1]) == 2
    assert s.subArrayRanges([10**9, -10**9]) == 2 * 10**9
    for _ in range(500):
        arr = [random.randint(-5, 5) for _ in range(random.randint(1, 12))]
        assert s.subArrayRanges(arr) == brute(arr)
    print("ok")
