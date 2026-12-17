# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
import random
from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            # min is right of mid if mid sits in the bigger left half
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]


if __name__ == "__main__":
    s = Solution()
    assert s.findMin([3, 4, 5, 1, 2]) == 1
    assert s.findMin([4, 5, 6, 7, 0, 1, 2]) == 0
    assert s.findMin([11, 13, 15, 17]) == 11
    assert s.findMin([1]) == 1
    assert s.findMin([2, 1]) == 1
    assert s.findMin([1, 2]) == 1
    assert s.findMin([-5, -3, -10, -8]) == -10
    for _ in range(300):
        arr = sorted(random.sample(range(-50, 50), random.randint(1, 10)))
        k = random.randint(0, len(arr) - 1)
        rot = arr[k:] + arr[:k]
        assert s.findMin(rot) == min(rot)
    print("ok")
