# https://leetcode.com/problems/smallest-string-with-swaps/
from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            parent[find(a)] = find(b)

        groups = defaultdict(list)
        for i in range(len(s)):
            groups[find(i)].append(i)

        res = list(s)
        # indices come out sorted already, just sort the letters and drop them in
        for idx in groups.values():
            for i, ch in zip(idx, sorted(s[i] for i in idx)):
                res[i] = ch
        return "".join(res)


def brute(s, pairs):
    seen = {s}
    stack = [s]
    while stack:
        cur = stack.pop()
        for a, b in pairs:
            t = list(cur)
            t[a], t[b] = t[b], t[a]
            t = "".join(t)
            if t not in seen:
                seen.add(t)
                stack.append(t)
    return min(seen)


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.smallestStringWithSwaps("dcab", [[0, 3], [1, 2]]) == "bacd"
    assert s.smallestStringWithSwaps("dcab", [[0, 3], [1, 2], [0, 2]]) == "abcd"
    assert s.smallestStringWithSwaps("cba", [[0, 1], [1, 2]]) == "abc"
    assert s.smallestStringWithSwaps("a", []) == "a"
    assert s.smallestStringWithSwaps("ba", []) == "ba"
    assert s.smallestStringWithSwaps("ba", [[1, 1], [0, 1], [0, 1]]) == "ab"
    assert s.smallestStringWithSwaps("udyyek", [[3, 3], [3, 0], [5, 1], [3, 1], [3, 4], [3, 5]]) == "deykuy"
    for _ in range(300):
        n = random.randint(1, 6)
        t = "".join(random.choice("abc") for _ in range(n))
        p = [[random.randrange(n), random.randrange(n)] for _ in range(random.randint(0, 4))]
        assert s.smallestStringWithSwaps(t, p) == brute(t, p)
    print("ok")
