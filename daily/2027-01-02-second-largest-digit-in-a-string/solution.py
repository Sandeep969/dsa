# https://leetcode.com/problems/second-largest-digit-in-a-string/


class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for c in s:
            if not c.isdigit():
                continue
            d = int(c)
            if d > first:
                first, second = d, first
            elif second < d < first:
                second = d
        return second


def brute(s):
    digits = sorted({int(c) for c in s if c.isdigit()})
    return digits[-2] if len(digits) > 1 else -1


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.secondHighest("dfa12321afd") == 2
    assert s.secondHighest("abc1111") == -1
    assert s.secondHighest("abc") == -1  # no digits at all
    assert s.secondHighest("9a0") == 0
    assert s.secondHighest("12") == 1
    assert s.secondHighest("998") == 8  # repeated max doesn't count

    random.seed(1)
    for _ in range(500):
        t = "".join(random.choice("ab0123456789") for _ in range(random.randint(1, 6)))
        assert s.secondHighest(t) == brute(t), t
    print("ok")
