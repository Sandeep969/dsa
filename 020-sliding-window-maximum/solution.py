# https://leetcode.com/problems/sliding-window-maximum/
from collections import deque


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq = deque()  # indexes, values decreasing from front to back
        out = []
        for i, x in enumerate(nums):
            while dq and nums[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if dq[0] <= i - k:
                dq.popleft()
            if i >= k - 1:
                out.append(nums[dq[0]])
        return out


def brute(nums, k):
    return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert s.maxSlidingWindow([1], 1) == [1]
    assert s.maxSlidingWindow([1, -1], 1) == [1, -1]
    assert s.maxSlidingWindow([9, 11], 2) == [11]
    assert s.maxSlidingWindow([4, 4, 4, 4], 2) == [4, 4, 4]
    assert s.maxSlidingWindow([7, 2, 4], 2) == [7, 4]
    assert s.maxSlidingWindow([1, 2, 3, 4, 5], 5) == [5]
    for _ in range(300):
        nums = [random.randint(-10, 10) for _ in range(random.randint(1, 15))]
        k = random.randint(1, len(nums))
        assert s.maxSlidingWindow(nums, k) == brute(nums, k), (nums, k)
    print("ok")
