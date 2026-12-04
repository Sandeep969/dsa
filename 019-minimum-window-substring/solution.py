# https://leetcode.com/problems/minimum-window-substring/
from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)
        best_start, best_len = 0, float("inf")
        left = 0
        for right, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
            if missing == 0:
                # shrink from the left while the window still covers t
                while need[s[left]] < 0:
                    need[s[left]] += 1
                    left += 1
                if right - left + 1 < best_len:
                    best_start, best_len = left, right - left + 1
                need[s[left]] += 1
                missing += 1
                left += 1
        return "" if best_len == float("inf") else s[best_start:best_start + best_len]


def brute(s, t):
    need = Counter(t)
    best = ""
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            if all(Counter(s[i:j])[c] >= n for c, n in need.items()):
                if not best or j - i < len(best):
                    best = s[i:j]
                break
    return best


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.minWindow("ADOBECODEBANC", "ABC") == "BANC"
    assert s.minWindow("a", "a") == "a"
    assert s.minWindow("a", "aa") == ""
    assert s.minWindow("ab", "b") == "b"
    assert s.minWindow("aa", "aa") == "aa"
    assert s.minWindow("abc", "cba") == "abc"
    assert s.minWindow("bba", "ab") == "ba"
    for _ in range(300):
        a = "".join(random.choice("abc") for _ in range(random.randint(1, 12)))
        b = "".join(random.choice("abc") for _ in range(random.randint(1, 4)))
        assert len(s.minWindow(a, b)) == len(brute(a, b)), (a, b)
    print("ok")
