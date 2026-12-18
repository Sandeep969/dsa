# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
import random
from itertools import product
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)
        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]
        # k * i * cost(l..r) summed over all pieces == sum of k * (suffix cost from each piece start)
        dp = [0] + [float("inf")] * n
        for r in range(1, n + 1):
            for l in range(r):
                cand = dp[l] + pn[r] * (pc[r] - pc[l]) + k * (pc[n] - pc[l])
                if cand < dp[r]:
                    dp[r] = cand
        return dp[n]


def brute(nums, cost, k):
    n = len(nums)
    best = float("inf")
    for cuts in product([0, 1], repeat=n - 1):
        total, start, idx = 0, 0, 1
        for r in range(n):
            if r == n - 1 or cuts[r]:
                total += (sum(nums[:r + 1]) + k * idx) * sum(cost[start:r + 1])
                start, idx = r + 1, idx + 1
        best = min(best, total)
    return best


if __name__ == "__main__":
    s = Solution()
    assert s.minimumCost([3, 1, 4], [4, 6, 6], 1) == 110
    assert s.minimumCost([4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7) == 985
    assert s.minimumCost([5], [3], 2) == 21
    assert s.minimumCost([1, 1], [1, 1], 1000) == 2004
    assert s.minimumCost([1, 1], [1, 1], 1) == 6
    for _ in range(300):
        n = random.randint(1, 8)
        nums = [random.randint(1, 10) for _ in range(n)]
        cost = [random.randint(1, 10) for _ in range(n)]
        k = random.randint(1, 10)
        assert s.minimumCost(nums, cost, k) == brute(nums, cost, k)
    print("ok")
