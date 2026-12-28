# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
from itertools import combinations
from typing import List


class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1

        ans = 0
        active = 0       # working bulbs covering position i
        covered = -1     # last position lit by a bulb we added
        for i in range(n):
            active += diff[i]
            if active == 0 and i > covered:
                ans += 1
                covered = i + 2  # bulb goes at i + 1
        return ans


def brute(lights):
    n = len(lights)
    dark = {i for i in range(n)
            if not any(v and abs(i - j) <= v for j, v in enumerate(lights))}
    for k in range(n + 1):
        for spots in combinations(range(n), k):
            if all(any(abs(i - j) <= 1 for j in spots) for i in dark):
                return k


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.minLights([0, 0, 0, 0]) == 2
    assert s.minLights([0, 0, 0, 2, 0]) == 1
    assert s.minLights([0]) == 1
    assert s.minLights([1]) == 0
    assert s.minLights([0, 0, 0]) == 1
    assert s.minLights([0, 0, 1, 0, 0]) == 2   # one dark spot on each side
    assert s.minLights([0, 1, 0, 0, 0, 0, 0]) == 2

    random.seed(1)
    for _ in range(500):
        n = random.randint(1, 9)
        lights = [random.choice([0, 0, 0, 0, 1, 2]) for _ in range(n)]
        assert s.minLights(lights) == brute(lights), lights
    print("ok")
