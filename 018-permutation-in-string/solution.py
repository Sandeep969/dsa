# https://leetcode.com/problems/permutation-in-string/
from itertools import permutations


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        if n > len(s2):
            return False
        need = [0] * 26
        have = [0] * 26
        for ch in s1:
            need[ord(ch) - 97] += 1
        for i, ch in enumerate(s2):
            have[ord(ch) - 97] += 1
            if i >= n:
                have[ord(s2[i - n]) - 97] -= 1
            if have == need:
                return True
        return False


def brute(s1, s2):
    return any("".join(p) in s2 for p in set(permutations(s1)))


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.checkInclusion("ab", "eidbaooo") is True
    assert s.checkInclusion("ab", "eidboaoo") is False
    assert s.checkInclusion("a", "a") is True
    assert s.checkInclusion("abc", "ab") is False
    assert s.checkInclusion("adc", "dcda") is True
    assert s.checkInclusion("aa", "aba") is False
    for _ in range(300):
        a = "".join(random.choice("abc") for _ in range(random.randint(1, 4)))
        b = "".join(random.choice("abc") for _ in range(random.randint(1, 8)))
        assert s.checkInclusion(a, b) == brute(a, b)
    print("ok")
