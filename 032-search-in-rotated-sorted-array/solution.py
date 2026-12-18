# https://leetcode.com/problems/search-in-rotated-sorted-array/
import random
from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            # one half is always sorted, check if target falls inside it
            if nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1


def brute(nums, target):
    return nums.index(target) if target in nums else -1


if __name__ == "__main__":
    s = Solution()
    assert s.search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert s.search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert s.search([1], 0) == -1
    assert s.search([1], 1) == 0
    assert s.search([3, 1], 1) == 1
    assert s.search([1, 3], 3) == 1
    assert s.search([5, 1, 3], 5) == 0
    for _ in range(500):
        arr = sorted(random.sample(range(-30, 30), random.randint(1, 10)))
        k = random.randint(0, len(arr) - 1)
        rot = arr[k:] + arr[:k]
        t = random.randint(-32, 32)
        assert s.search(rot, t) == brute(rot, t)
    print("ok")
