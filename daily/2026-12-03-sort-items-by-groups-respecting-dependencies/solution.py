# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/
from collections import defaultdict, deque
from itertools import permutations


class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # give every ungrouped item its own group
        group = group[:]
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        def topo(nodes, edges, indeg):
            q = deque(x for x in nodes if indeg[x] == 0)
            order = []
            while q:
                x = q.popleft()
                order.append(x)
                for y in edges[x]:
                    indeg[y] -= 1
                    if indeg[y] == 0:
                        q.append(y)
            return order if len(order) == len(nodes) else None

        item_edges = defaultdict(list)
        item_indeg = [0] * n
        group_edges = defaultdict(list)
        group_indeg = [0] * m
        for i in range(n):
            for b in beforeItems[i]:
                item_edges[b].append(i)
                item_indeg[i] += 1
                if group[b] != group[i]:
                    group_edges[group[b]].append(group[i])
                    group_indeg[group[i]] += 1

        item_order = topo(range(n), item_edges, item_indeg)
        group_order = topo(range(m), group_edges, group_indeg)
        if item_order is None or group_order is None:
            return []

        # item order is already valid inside each group, just bucket it
        buckets = defaultdict(list)
        for i in item_order:
            buckets[group[i]].append(i)
        return [i for g in group_order for i in buckets[g]]


def valid(n, group, before, res):
    if sorted(res) != list(range(n)):
        return False
    pos = {x: i for i, x in enumerate(res)}
    for i in range(n):
        if any(pos[b] > pos[i] for b in before[i]):
            return False
    seen, prev = set(), None
    for x in res:
        g = group[x]
        if g != -1 and g != prev and g in seen:
            return False
        seen.add(g)
        prev = g
    return True


def brute(n, group, before):
    return any(valid(n, group, before, list(p)) for p in permutations(range(n)))


if __name__ == "__main__":
    import random

    s = Solution()
    g = [-1, -1, 1, 0, 0, 1, 0, -1]
    b1 = [[], [6], [5], [6], [3, 6], [], [], []]
    assert valid(8, g, b1, s.sortItems(8, 2, g, b1))
    assert s.sortItems(8, 2, g, [[], [6], [5], [6], [3], [], [4], []]) == []
    assert s.sortItems(1, 1, [-1], [[]]) == [0]
    assert s.sortItems(2, 1, [0, 0], [[1], [0]]) == []
    # 0 and 2 share a group but 1 (other group) has to sit between them
    assert s.sortItems(3, 2, [0, 1, 0], [[], [0], [1]]) == []
    assert valid(3, [0, -1, 0], [[], [], [0]], s.sortItems(3, 1, [0, -1, 0], [[], [], [0]]))
    for _ in range(300):
        n = random.randint(1, 6)
        m = random.randint(1, n)
        grp = [random.randint(-1, m - 1) for _ in range(n)]
        bef = [[j for j in range(n) if j != i and random.random() < 0.2] for i in range(n)]
        res = s.sortItems(n, m, grp, bef)
        if res:
            assert valid(n, grp, bef, res)
        else:
            assert not brute(n, grp, bef)
    print("ok")
