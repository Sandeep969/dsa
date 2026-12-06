# https://leetcode.com/problems/valid-arrangement-of-pairs/
from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        balance = defaultdict(int)  # out degree minus in degree
        for a, b in pairs:
            graph[a].append(b)
            balance[a] += 1
            balance[b] -= 1

        start = pairs[0][0]
        for node, d in balance.items():
            if d == 1:
                start = node
                break

        # hierholzer, iterative so big inputs do not blow the stack
        path = []
        stack = [start]
        while stack:
            u = stack[-1]
            if graph[u]:
                stack.append(graph[u].pop())
            else:
                path.append(stack.pop())
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]


def valid(pairs, out):
    if sorted(out) != sorted(pairs):
        return False
    return all(out[i - 1][1] == out[i][0] for i in range(1, len(out)))


def random_trail(rng):
    n = rng.randint(2, 5)
    used = set()
    cur = rng.randrange(n)
    edges = []
    for _ in range(rng.randint(1, 10)):
        choices = [v for v in range(n) if v != cur and (cur, v) not in used]
        if not choices:
            break
        nxt = rng.choice(choices)
        used.add((cur, nxt))
        edges.append([cur, nxt])
        cur = nxt
    rng.shuffle(edges)
    return edges


if __name__ == "__main__":
    import random

    s = Solution()
    assert valid([[5, 1], [4, 5], [11, 9], [9, 4]], s.validArrangement([[5, 1], [4, 5], [11, 9], [9, 4]]))
    assert valid([[1, 3], [3, 2], [2, 1]], s.validArrangement([[1, 3], [3, 2], [2, 1]]))
    assert valid([[1, 2], [1, 3], [2, 1]], s.validArrangement([[1, 2], [1, 3], [2, 1]]))
    assert s.validArrangement([[7, 8]]) == [[7, 8]]
    assert valid([[1, 2], [2, 3], [3, 1]], s.validArrangement([[1, 2], [2, 3], [3, 1]]))
    assert valid([[2, 1], [1, 2]], s.validArrangement([[2, 1], [1, 2]]))
    rng = random.Random(7)
    for _ in range(500):
        p = random_trail(rng)
        assert valid(p, s.validArrangement(p)), p
    print("ok")
