# https://leetcode.com/problems/koko-eating-bananas/
import random
from typing import List


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        while lo < hi:
            k = (lo + hi) // 2
            hours = sum((p + k - 1) // k for p in piles)  # ceil(p / k)
            if hours <= h:
                hi = k
            else:
                lo = k + 1
        return lo


def brute(piles, h):
    k = 1
    while sum((p + k - 1) // k for p in piles) > h:
        k += 1
    return k


if __name__ == "__main__":
    s = Solution()
    assert s.minEatingSpeed([3, 6, 7, 11], 8) == 4
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
    assert s.minEatingSpeed([1], 1) == 1
    assert s.minEatingSpeed([1000000000], 2) == 500000000
    assert s.minEatingSpeed([312884470], 312884469) == 2
    assert s.minEatingSpeed([5, 5, 5], 100) == 1
    for _ in range(300):
        piles = [random.randint(1, 30) for _ in range(random.randint(1, 6))]
        h = random.randint(len(piles), 60)
        assert s.minEatingSpeed(piles, h) == brute(piles, h)
    print("ok")
