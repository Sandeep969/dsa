# 278. First Bad Version (Easy)

https://leetcode.com/problems/first-bad-version/

Versions are good up to some point and bad after it. Find where it flips, with as few API calls as possible.

- brute force: check 1, 2, 3... until one is bad, O(n) calls, way too slow for n near 2^31
- the answers look like F F F T T T, so binary search for the first T
- mid is bad: the answer is mid or something before it, so `hi = mid` (not mid - 1)
- mid is good: the answer is after it, so `lo = mid + 1`
- loop while `lo < hi`, they end up on the same version and that's the answer
- a bad version always exists, so no need for a "not found" case
- `(lo + hi)` can overflow in java/c++, use `lo + (hi - lo) / 2` there. fine in python

O(log n) time, O(1) space.
