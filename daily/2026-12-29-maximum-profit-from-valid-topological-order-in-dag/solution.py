# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
from itertools import permutations
from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        before = [0] * n  # bitmask of direct prerequisites
        after = [0] * n
        for u, v in edges:
            before[v] |= 1 << u
            after[u] |= 1 << v

        # if i is smaller than j, needs nothing extra and blocks at least as much,
        # putting i first never hurts, so make it a prerequisite of j
        need = before[:]
        for i in range(n):
            for j in range(n):
                if (score[i], i) < (score[j], j):
                    if before[i] | before[j] == before[j] and after[i] | after[j] == after[i]:
                        need[j] |= 1 << i

        dp = {0: 0}  # set of placed nodes -> best profit
        for pos in range(1, n + 1):
            nxt = {}
            for mask, profit in dp.items():
                for i in range(n):
                    if not mask >> i & 1 and need[i] & mask == need[i]:
                        m = mask | 1 << i
                        p = profit + score[i] * pos
                        if p > nxt.get(m, 0):
                            nxt[m] = p
            dp = nxt
        return dp[(1 << n) - 1]


def brute(n, edges, score):
    best = 0
    for order in permutations(range(n)):
        pos = {x: i + 1 for i, x in enumerate(order)}
        if all(pos[u] < pos[v] for u, v in edges):
            best = max(best, sum(score[x] * pos[x] for x in order))
    return best


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.maxProfit(2, [[0, 1]], [2, 3]) == 8
    assert s.maxProfit(3, [[0, 1], [0, 2]], [1, 6, 3]) == 25
    assert s.maxProfit(1, [], [7]) == 7
    assert s.maxProfit(2, [[0, 1]], [9, 1]) == 11         # forced into the bad order
    assert s.maxProfit(3, [], [3, 1, 2]) == 14            # no edges, just sorted
    assert s.maxProfit(22, [], [5] * 22) == 5 * 253       # all ties at max n

    random.seed(1)
    for _ in range(400):
        n = random.randint(1, 6)
        label = random.sample(range(n), n)
        density = random.random()
        edges = [[label[i], label[j]] for i in range(n) for j in range(i + 1, n) if random.random() < density]
        score = [random.randint(1, 6) for _ in range(n)]
        assert s.maxProfit(n, edges, score) == brute(n, edges, score), (n, edges, score)
    print("ok")
