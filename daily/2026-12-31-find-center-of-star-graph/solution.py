# https://leetcode.com/problems/find-center-of-star-graph/
from typing import List


class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        # the center is in every edge, so it's whatever the first two share
        a, b = edges[0]
        return a if a in edges[1] else b


if __name__ == "__main__":
    s = Solution()
    assert s.findCenter([[1, 2], [2, 3], [4, 2]]) == 2
    assert s.findCenter([[1, 2], [5, 1], [1, 3], [1, 4]]) == 1
    assert s.findCenter([[1, 3], [2, 3]]) == 3  # smallest graph
    assert s.findCenter([[3, 1], [3, 2]]) == 3
    assert s.findCenter([[1, 3], [3, 2]]) == 3
    n = 10**5
    assert s.findCenter([[i, n] for i in range(1, n)]) == n
    print("ok")
