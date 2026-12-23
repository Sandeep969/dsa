# https://leetcode.com/problems/total-appeal-of-a-string/
import random


class Solution:
    def appealSum(self, s: str) -> int:
        last = {}  # char -> last index
        total = cur = 0  # cur = appeal of all substrings ending at i
        for i, c in enumerate(s):
            cur += i - last.get(c, -1)
            last[c] = i
            total += cur
        return total


def brute(s):
    n = len(s)
    return sum(len(set(s[i:j])) for i in range(n) for j in range(i + 1, n + 1))


if __name__ == "__main__":
    sol = Solution()
    assert sol.appealSum("abbca") == 28
    assert sol.appealSum("code") == 20
    assert sol.appealSum("a") == 1
    assert sol.appealSum("aaaa") == 10  # every substring has appeal 1
    assert sol.appealSum("ab") == 4
    assert sol.appealSum("a" * 100000) == 100000 * 100001 // 2
    for _ in range(300):
        t = "".join(random.choices("abcd", k=random.randint(1, 12)))
        assert sol.appealSum(t) == brute(t), t
    print("ok")
