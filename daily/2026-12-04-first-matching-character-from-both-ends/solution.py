# https://leetcode.com/problems/first-matching-character-from-both-ends/
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1


def brute(s):
    n = len(s)
    for i in range(n):
        if s[i] == s[n - 1 - i]:
            return i
    return -1


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.firstMatchingIndex("abcacbd") == 1
    assert s.firstMatchingIndex("abc") == 1
    assert s.firstMatchingIndex("abcdab") == -1
    assert s.firstMatchingIndex("a") == 0
    assert s.firstMatchingIndex("ab") == -1
    assert s.firstMatchingIndex("aa") == 0
    assert s.firstMatchingIndex("zyx") == 1
    for _ in range(300):
        t = "".join(random.choice("abc") for _ in range(random.randint(1, 10)))
        assert s.firstMatchingIndex(t) == brute(t), t
    print("ok")
