# https://leetcode.com/problems/trapping-rain-water/
import random
from typing import List


class Solution:
    def trap(self, height: List[int]) -> int:
        lo, hi = 0, len(height) - 1
        left_max = right_max = 0
        water = 0
        while lo < hi:
            # the side with the lower wall is bounded by its own max,
            # since the other side already has something at least as tall
            if height[lo] < height[hi]:
                left_max = max(left_max, height[lo])
                water += left_max - height[lo]
                lo += 1
            else:
                right_max = max(right_max, height[hi])
                water += right_max - height[hi]
                hi -= 1
        return water


def brute(height):
    total = 0
    for i in range(len(height)):
        total += min(max(height[: i + 1]), max(height[i:])) - height[i]
    return total


if __name__ == "__main__":
    s = Solution()
    assert s.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert s.trap([4, 2, 0, 3, 2, 5]) == 9
    assert s.trap([1]) == 0
    assert s.trap([1, 2, 3, 4]) == 0
    assert s.trap([4, 3, 2, 1]) == 0
    assert s.trap([3, 0, 3]) == 3
    assert s.trap([2, 0, 2, 0, 2]) == 4
    for _ in range(500):
        h = [random.randint(0, 6) for _ in range(random.randint(1, 10))]
        assert s.trap(h) == brute(h), h
    print("ok")
