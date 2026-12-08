# https://leetcode.com/problems/minimum-average-difference/
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        best = -1
        best_i = 0
        for i, v in enumerate(nums):
            left += v
            rest = n - i - 1
            right = (total - left) // rest if rest else 0
            d = abs(left // (i + 1) - right)
            if best == -1 or d < best:
                best, best_i = d, i
        return best_i


def brute(nums):
    n = len(nums)
    best, best_i = None, 0
    for i in range(n):
        a = sum(nums[: i + 1]) // (i + 1)
        tail = nums[i + 1 :]
        b = sum(tail) // len(tail) if tail else 0
        d = abs(a - b)
        if best is None or d < best:
            best, best_i = d, i
    return best_i


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.minimumAverageDifference([2, 5, 3, 9, 5, 3]) == 3
    assert s.minimumAverageDifference([0]) == 0
    assert s.minimumAverageDifference([1, 1, 1]) == 0
    assert s.minimumAverageDifference([2, 0]) == 1
    assert s.minimumAverageDifference([4, 2, 0]) == 2
    assert s.minimumAverageDifference([100000]) == 0
    assert s.minimumAverageDifference([0, 0, 0, 0]) == 0
    for _ in range(400):
        a = [random.randint(0, 20) for _ in range(random.randint(1, 9))]
        assert s.minimumAverageDifference(a) == brute(a), a
    print("ok")
