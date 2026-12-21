# https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
import random
import re
from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        # diff > 0: s1 has diff wildcard chars that s2 still needs to cover, diff < 0 the other way
        @lru_cache(None)
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0
            if i < n and s1[i].isdigit():
                val, k = 0, i
                while k < n and s1[k].isdigit():
                    val = val * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + val):
                        return True
                return False
            if j < m and s2[j].isdigit():
                val, k = 0, j
                while k < m and s2[k].isdigit():
                    val = val * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - val):
                        return True
                return False
            # only letters (or end) at both pointers now
            if diff > 0:
                return j < m and dfs(i, j + 1, diff - 1)
            if diff < 0:
                return i < n and dfs(i + 1, j, diff + 1)
            return i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)


def patterns(s):
    # every way to read s, with each number turned into that many '?'
    if not s:
        return {""}
    if not s[0].isdigit():
        return {s[0] + rest for rest in patterns(s[1:])}
    out = set()
    k = 0
    while k < len(s) and s[k].isdigit():
        k += 1
        out |= {"?" * int(s[:k]) + rest for rest in patterns(s[k:])}
    return out


def brute(s1, s2):
    def fits(x, y):
        return len(x) == len(y) and all(a == b or "?" in (a, b) for a, b in zip(x, y))
    return any(fits(x, y) for x in patterns(s1) for y in patterns(s2))


def rand_enc():
    while True:
        s = "".join(random.choice("ab12") for _ in range(random.randint(1, 7)))
        if not re.search(r"\d{4}", s):
            return s


if __name__ == "__main__":
    s = Solution()
    assert s.possiblyEquals("internationalization", "i18n")
    assert s.possiblyEquals("l123e", "44")
    assert not s.possiblyEquals("a5b", "c5b")
    assert s.possiblyEquals("112s", "g841")
    assert not s.possiblyEquals("ab", "a2")
    assert s.possiblyEquals("a", "1")
    assert not s.possiblyEquals("1", "2")
    assert s.possiblyEquals("a" * 40, "a999a" * 8) is False
    assert s.possiblyEquals("x" + "9" * 3 + "y", "x999y")
    for _ in range(1500):
        a, b = rand_enc(), rand_enc()
        assert s.possiblyEquals(a, b) == brute(a, b), (a, b)
    print("ok")
