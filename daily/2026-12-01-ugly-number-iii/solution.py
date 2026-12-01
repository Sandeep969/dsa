# https://leetcode.com/problems/ugly-number-iii/
from math import gcd


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = a * b // gcd(a, b)
        ac = a * c // gcd(a, c)
        bc = b * c // gcd(b, c)
        abc = ab * c // gcd(ab, c)

        def count(x: int) -> int:
            # inclusion exclusion over divisibility by a, b, c
            return x // a + x // b + x // c - x // ab - x // ac - x // bc + x // abc

        # binary search the smallest x that has at least n ugly numbers <= x
        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    s = Solution()
    assert s.nthUglyNumber(3, 2, 3, 5) == 4
    assert s.nthUglyNumber(4, 2, 3, 4) == 6
    assert s.nthUglyNumber(5, 2, 11, 13) == 10
    assert s.nthUglyNumber(1, 1, 1, 1) == 1
    assert s.nthUglyNumber(7, 4, 6, 8) == 20
    assert s.nthUglyNumber(10, 6, 4, 9) == 27
    assert s.nthUglyNumber(20, 3, 5, 7) == 36
    print("ok")
