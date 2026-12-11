# https://leetcode.com/problems/subsequence-after-one-replacement/


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        INF = m + 1

        # pre[i] = chars of t eaten by matching s[:i] greedily from the left
        pre = [0] * (n + 1)
        j = 0
        for i, ch in enumerate(s):
            while j < m and t[j] != ch:
                j += 1
            pre[i + 1] = j + 1 if j < m else INF
            j += 1

        # suf[i] = largest k with s[i:] a subsequence of t[k:], -1 if there is none
        suf = [-1] * (n + 1)
        suf[n] = m
        k = m - 1
        for i in range(n - 1, -1, -1):
            while k >= 0 and t[k] != s[i]:
                k -= 1
            if k < 0:
                break
            suf[i] = k
            k -= 1

        if pre[n] <= m:  # already a subsequence, replacement is optional
            return True
        # replace s[i]: prefix eats pre[i] chars, the new char eats t[pre[i]], rest must fit after
        return any(pre[i] <= m and pre[i] < suf[i + 1] for i in range(n))


def is_sub(a, b):
    it = iter(b)
    return all(c in it for c in a)


def brute(s, t):
    if is_sub(s, t):
        return True
    letters = set(t) | {"q"}
    return any(
        is_sub(s[:i] + c + s[i + 1:], t) for i in range(len(s)) for c in letters
    )


if __name__ == "__main__":
    import random

    sol = Solution()
    assert sol.canMakeSubsequence("cat", "chat") is True
    assert sol.canMakeSubsequence("plane", "apple") is False
    assert sol.canMakeSubsequence("a", "b") is True
    assert sol.canMakeSubsequence("abc", "abc") is True
    assert sol.canMakeSubsequence("ab", "a") is False
    assert sol.canMakeSubsequence("ab", "ba") is False
    assert sol.canMakeSubsequence("ba", "aa") is True
    assert sol.canMakeSubsequence("abz", "abc") is True
    for _ in range(500):
        s = "".join(random.choice("abc") for _ in range(random.randint(1, 7)))
        t = "".join(random.choice("abc") for _ in range(random.randint(1, 7)))
        assert sol.canMakeSubsequence(s, t) == brute(s, t), (s, t)
    print("ok")
