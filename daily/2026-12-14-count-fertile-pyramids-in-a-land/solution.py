# https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(rows: List[List[int]]) -> int:
            # dp[j] = tallest pyramid with apex at (i, j), rows walked bottom up
            n = len(rows[0])
            total = 0
            below = [0] * n
            for row in reversed(rows):
                cur = [0] * n
                for j in range(n):
                    if not row[j]:
                        continue
                    if j == 0 or j == n - 1:
                        cur[j] = 1  # outside the grid is barren, so no room to widen
                    else:
                        cur[j] = 1 + min(below[j - 1], below[j], below[j + 1])
                    total += cur[j] - 1  # heights 2..cur[j] are all valid plots
                below = cur
            return total

        return count(grid) + count(grid[::-1])


def brute(grid):
    m, n = len(grid), len(grid[0])

    def ok(cells):
        return all(0 <= i < m and 0 <= j < n and grid[i][j] for i, j in cells)

    total = 0
    for r in range(m):
        for c in range(n):
            for h in range(2, m + 1):
                down = [(i, j) for i in range(r, r + h) for j in range(c - (i - r), c + (i - r) + 1)]
                up = [(i, j) for i in range(r - h + 1, r + 1) for j in range(c - (r - i), c + (r - i) + 1)]
                total += ok(down) + ok(up)
    return total


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.countPyramids([[0, 1, 1, 0], [1, 1, 1, 1]]) == 2
    assert s.countPyramids([[1, 1, 1], [1, 1, 1]]) == 2
    assert s.countPyramids([[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]]) == 13
    assert s.countPyramids([[1, 1, 1, 1, 1]]) == 0  # one row cannot reach height 2
    assert s.countPyramids([[1], [1], [1]]) == 0  # one column has no room to widen
    assert s.countPyramids([[0, 0], [0, 0]]) == 0
    assert s.countPyramids([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == 0  # barren centre breaks every plot
    for _ in range(300):
        m, n = random.randint(1, 5), random.randint(1, 5)
        g = [[random.randint(0, 1) for _ in range(n)] for _ in range(m)]
        assert s.countPyramids(g) == brute(g), g
    print("ok")
