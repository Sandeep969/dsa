# https://leetcode.com/problems/bulb-switcher/
from math import isqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        # only perfect squares have an odd number of divisors
        return isqrt(n)


def brute(n):
    on = [False] * (n + 1)
    for step in range(1, n + 1):
        for i in range(step, n + 1, step):
            on[i] = not on[i]
    return sum(on)


if __name__ == "__main__":
    s = Solution()
    assert s.bulbSwitch(3) == 1
    assert s.bulbSwitch(0) == 0
    assert s.bulbSwitch(1) == 1
    assert s.bulbSwitch(4) == 2
    assert s.bulbSwitch(8) == 2
    assert s.bulbSwitch(9) == 3
    assert s.bulbSwitch(10**9) == 31622
    for n in range(150):
        assert s.bulbSwitch(n) == brute(n), n
    print("ok")
