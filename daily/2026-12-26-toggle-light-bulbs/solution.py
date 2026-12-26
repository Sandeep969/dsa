# https://leetcode.com/problems/toggle-light-bulbs/
from typing import List


class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        on = set()
        for b in bulbs:
            on ^= {b}
        return sorted(on)


if __name__ == "__main__":
    s = Solution()
    assert s.toggleLightBulbs([10, 30, 20, 10]) == [20, 30]
    assert s.toggleLightBulbs([100, 100]) == []
    assert s.toggleLightBulbs([1]) == [1]
    assert s.toggleLightBulbs([5, 5, 5]) == [5]
    assert s.toggleLightBulbs([100, 1, 50]) == [1, 50, 100]
    assert s.toggleLightBulbs([2, 3, 2, 3, 2]) == [2]
    print("ok")
