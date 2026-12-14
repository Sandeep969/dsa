# https://leetcode.com/problems/binary-search/
from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:  # inclusive range, so lo == hi still has one candidate
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1


def brute(nums, target):
    for i, n in enumerate(nums):
        if n == target:
            return i
    return -1


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert s.search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert s.search([5], 5) == 0
    assert s.search([5], -5) == -1
    assert s.search([2, 5], 5) == 1
    assert s.search([1, 2, 3, 4], 1) == 0
    assert s.search([1, 2, 3, 4], 4) == 3
    for _ in range(500):
        nums = sorted(random.sample(range(-20, 20), random.randint(1, 10)))
        t = random.randint(-22, 22)
        assert s.search(nums, t) == brute(nums, t), (nums, t)
    print("ok")
