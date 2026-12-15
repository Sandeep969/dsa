# https://leetcode.com/problems/find-all-groups-of-farmland/
from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        out = []
        for i in range(m):
            for j in range(n):
                # only start from the top left cell of a block
                if not land[i][j]:
                    continue
                if (i and land[i - 1][j]) or (j and land[i][j - 1]):
                    continue
                r = i
                while r + 1 < m and land[r + 1][j]:
                    r += 1
                c = j
                while c + 1 < n and land[i][c + 1]:
                    c += 1
                out.append([i, j, r, c])
        return out


def brute(land):
    # flood fill, bounding box of each component
    m, n = len(land), len(land[0])
    seen = [[False] * n for _ in range(m)]
    out = []
    for i in range(m):
        for j in range(n):
            if not land[i][j] or seen[i][j]:
                continue
            stack, cells = [(i, j)], []
            seen[i][j] = True
            while stack:
                r, c = stack.pop()
                cells.append((r, c))
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < m and 0 <= nc < n and land[nr][nc] and not seen[nr][nc]:
                        seen[nr][nc] = True
                        stack.append((nr, nc))
            rs = [r for r, _ in cells]
            cs = [c for _, c in cells]
            out.append([min(rs), min(cs), max(rs), max(cs)])
    return out


def random_land(rng, m, n):
    # drop non touching rectangles so every group really is a rectangle
    land = [[0] * n for _ in range(m)]
    for _ in range(rng.randint(0, 5)):
        r1, r2 = sorted(rng.sample(range(m), 2) if m > 1 else [0, 0])
        c1, c2 = sorted(rng.sample(range(n), 2) if n > 1 else [0, 0])
        r2, c2 = min(r2, r1 + 2), min(c2, c1 + 2)
        pad = [
            land[r][c]
            for r in range(max(0, r1 - 1), min(m, r2 + 2))
            for c in range(max(0, c1 - 1), min(n, c2 + 2))
        ]
        if any(pad):
            continue
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                land[r][c] = 1
    return land


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.findFarmland([[1, 0, 0], [0, 1, 1], [0, 1, 1]]) == [[0, 0, 0, 0], [1, 1, 2, 2]]
    assert s.findFarmland([[1, 1], [1, 1]]) == [[0, 0, 1, 1]]
    assert s.findFarmland([[0]]) == []
    assert s.findFarmland([[1]]) == [[0, 0, 0, 0]]
    assert s.findFarmland([[1, 0, 1, 0, 1]]) == [[0, 0, 0, 0], [0, 2, 0, 2], [0, 4, 0, 4]]
    assert s.findFarmland([[1], [0], [1], [1]]) == [[0, 0, 0, 0], [2, 0, 3, 0]]
    assert s.findFarmland([[0, 0], [0, 0]]) == []

    rng = random.Random(7)
    for _ in range(600):
        g = random_land(rng, rng.randint(1, 6), rng.randint(1, 6))
        assert sorted(s.findFarmland(g)) == sorted(brute(g)), g
    print("ok")
