# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
import random
from collections import Counter
from itertools import combinations


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values(), reverse=True)
        return sum(freq[k:])


def brute(s, k):
    # try every set of k letters to keep
    letters = set(s)
    if len(letters) <= k:
        return 0
    return min(sum(c not in keep for c in s) for keep in combinations(letters, k))


if __name__ == "__main__":
    s = Solution()
    assert s.minDeletion("abc", 2) == 1
    assert s.minDeletion("aabb", 2) == 0
    assert s.minDeletion("yyyzz", 1) == 2
    assert s.minDeletion("a", 16) == 0
    assert s.minDeletion("zzzz", 1) == 0
    assert s.minDeletion("abcdefghijklmnop", 1) == 15
    assert s.minDeletion("abacabad", 2) == 2
    for _ in range(300):
        t = "".join(random.choices("abcdef", k=random.randint(1, 16)))
        k = random.randint(1, 7)
        assert s.minDeletion(t, k) == brute(t, k), (t, k)
    print("ok")
