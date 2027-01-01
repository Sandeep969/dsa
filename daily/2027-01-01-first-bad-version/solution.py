# https://leetcode.com/problems/first-bad-version/

first_bad = 1  # leetcode provides isBadVersion, this is a local stand-in
calls = 0


def isBadVersion(version: int) -> bool:
    global calls
    calls += 1
    return version >= first_bad


class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if isBadVersion(mid):
                hi = mid  # mid could be the first bad one, keep it
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    def run(n, bad):
        global first_bad, calls
        first_bad, calls = bad, 0
        return Solution().firstBadVersion(n)

    assert run(5, 4) == 4
    assert run(1, 1) == 1
    assert run(2, 1) == 1
    assert run(2, 2) == 2
    assert run(2**31 - 1, 2**31 - 1) == 2**31 - 1
    assert run(2**31 - 1, 1702766719) == 1702766719
    assert calls <= 31  # log2(n), not a linear scan
    assert all(run(n, b) == b for n in range(1, 30) for b in range(1, n + 1))
    print("ok")
