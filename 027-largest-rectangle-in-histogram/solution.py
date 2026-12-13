# https://leetcode.com/problems/largest-rectangle-in-histogram/
from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # indices, heights strictly increasing
        best = 0
        for i in range(len(heights) + 1):
            h = 0 if i == len(heights) else heights[i]  # sentinel drains the stack
            while stack and heights[stack[-1]] >= h:
                top = stack.pop()
                left = stack[-1] + 1 if stack else 0
                best = max(best, heights[top] * (i - left))
            stack.append(i)
        return best


def brute(heights):
    best = 0
    for i, h in enumerate(heights):
        lo = i
        while lo > 0 and heights[lo - 1] >= h:
            lo -= 1
        hi = i
        while hi + 1 < len(heights) and heights[hi + 1] >= h:
            hi += 1
        best = max(best, h * (hi - lo + 1))
    return best


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.largestRectangleArea([2, 1, 5, 6, 2, 3]) == 10
    assert s.largestRectangleArea([2, 4]) == 4
    assert s.largestRectangleArea([0]) == 0
    assert s.largestRectangleArea([5]) == 5
    assert s.largestRectangleArea([3, 3, 3, 3]) == 12
    assert s.largestRectangleArea([1, 2, 3, 4, 5]) == 9
    assert s.largestRectangleArea([5, 4, 3, 2, 1]) == 9
    assert s.largestRectangleArea([4, 0, 4]) == 4
    for _ in range(500):
        hs = [random.randint(0, 6) for _ in range(random.randint(1, 9))]
        assert s.largestRectangleArea(hs) == brute(hs), hs
    print("ok")
