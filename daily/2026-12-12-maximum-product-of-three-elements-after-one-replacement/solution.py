# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/

LIMIT = 10**5


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        a = b = 0  # two biggest absolute values
        for x in nums:
            v = abs(x)
            if v > a:
                a, b = v, a
            elif v > b:
                b = v
        # keep those two, replace some other index with +LIMIT or -LIMIT to fix the sign
        return a * b * LIMIT


def fast(nums, limit):
    # same idea with a tunable range so the brute force can stay small
    vals = sorted(map(abs, nums), reverse=True)
    return vals[0] * vals[1] * limit


def brute(nums, limit):
    import itertools

    best = None
    for k in range(len(nums)):
        for r in range(-limit, limit + 1):
            mod = nums[:k] + [r] + nums[k + 1 :]
            for x, y, z in itertools.combinations(mod, 3):
                p = x * y * z
                if best is None or p > best:
                    best = p
    return best


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.maxProduct([-5, 7, 0]) == 3500000
    assert s.maxProduct([-4, -2, -1, -3]) == 1200000
    assert s.maxProduct([0, 10, 0]) == 0
    assert s.maxProduct([0, 0, 0]) == 0
    assert s.maxProduct([1, 2, 3]) == 600000
    assert s.maxProduct([3, -3, 0]) == 900000
    assert s.maxProduct([-100000, -100000, 5]) == 10**15
    assert s.maxProduct([-3, 4, 0, -4]) == 1600000  # beats the untouched triple -3*4*-4
    for _ in range(200):
        # values must sit inside the replacement range, that is what makes the formula hold
        limit = random.randint(1, 4)
        nums = [random.randint(-limit, limit) for _ in range(random.randint(3, 5))]
        assert fast(nums, limit) == brute(nums, limit), (nums, limit)
        assert s.maxProduct(nums) == fast(nums, LIMIT), nums
    print("ok")
