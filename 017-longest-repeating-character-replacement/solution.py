# https://leetcode.com/problems/longest-repeating-character-replacement/
from collections import Counter


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = Counter()
        left = 0
        top = 0
        for right, ch in enumerate(s):
            count[ch] += 1
            top = max(top, count[ch])
            # window only needs to never shrink, so a stale top is fine
            if right - left + 1 - top > k:
                count[s[left]] -= 1
                left += 1
        return len(s) - left


def brute(s, k):
    best = 0
    for i in range(len(s)):
        c = Counter()
        for j in range(i, len(s)):
            c[s[j]] += 1
            if j - i + 1 - max(c.values()) <= k:
                best = max(best, j - i + 1)
    return best


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.characterReplacement("ABAB", 2) == 4
    assert s.characterReplacement("AABABBA", 1) == 4
    assert s.characterReplacement("A", 0) == 1
    assert s.characterReplacement("ABCD", 0) == 1
    assert s.characterReplacement("AAAA", 2) == 4
    assert s.characterReplacement("ABBB", 2) == 4
    assert s.characterReplacement("ABCDE", 1) == 2
    for _ in range(300):
        t = "".join(random.choice("ABC") for _ in range(random.randint(1, 10)))
        k = random.randint(0, len(t))
        assert s.characterReplacement(t, k) == brute(t, k)
    print("ok")
