# https://leetcode.com/problems/process-restricted-friend-requests/
import random
from typing import List


class Solution:
    def friendRequests(
        self, n: int, restrictions: List[List[int]], requests: List[List[int]]
    ) -> List[bool]:
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        res = []
        for u, v in requests:
            pu, pv = find(u), find(v)
            ok = True
            if pu != pv:
                # merging is bad if any restricted pair ends up split across these two groups
                for x, y in restrictions:
                    px, py = find(x), find(y)
                    if (px == pu and py == pv) or (px == pv and py == pu):
                        ok = False
                        break
                if ok:
                    parent[pu] = pv
            res.append(ok)
        return res


def brute(n, restrictions, requests):
    edges = []
    res = []
    for u, v in requests:
        trial = edges + [(u, v)]
        adj = [[] for _ in range(n)]
        for a, b in trial:
            adj[a].append(b)
            adj[b].append(a)
        comp = [-1] * n
        for s in range(n):
            if comp[s] == -1:
                comp[s] = s
                stack = [s]
                while stack:
                    a = stack.pop()
                    for b in adj[a]:
                        if comp[b] == -1:
                            comp[b] = s
                            stack.append(b)
        ok = all(comp[x] != comp[y] for x, y in restrictions)
        if ok:
            edges = trial
        res.append(ok)
    return res


if __name__ == "__main__":
    s = Solution()
    assert s.friendRequests(3, [[0, 1]], [[0, 2], [2, 1]]) == [True, False]
    assert s.friendRequests(3, [[0, 1]], [[1, 2], [0, 2]]) == [True, False]
    assert s.friendRequests(5, [[0, 1], [1, 2], [2, 3]], [[0, 4], [1, 2], [3, 1], [3, 4]]) == [True, False, True, False]
    assert s.friendRequests(2, [], [[0, 1], [1, 0]]) == [True, True]
    assert s.friendRequests(2, [[0, 1]], [[0, 1], [1, 0]]) == [False, False]
    # already in the same group is always fine
    assert s.friendRequests(4, [[0, 3]], [[0, 1], [1, 2], [0, 2], [2, 3]]) == [True, True, True, False]
    for _ in range(300):
        n = random.randint(2, 7)
        pairs = [(a, b) for a in range(n) for b in range(n) if a != b]
        rs = [list(random.choice(pairs)) for _ in range(random.randint(0, 4))]
        qs = [list(random.choice(pairs)) for _ in range(random.randint(1, 8))]
        assert s.friendRequests(n, rs, qs) == brute(n, rs, qs), (n, rs, qs)
    print("ok")
