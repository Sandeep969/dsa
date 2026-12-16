# 30. Koko Eating Bananas (Medium)

https://leetcode.com/problems/koko-eating-bananas/

Find the slowest eating speed that still lets koko finish every pile within h hours, one pile per hour max.

- brute force: try k = 1, 2, 3... until the total hours fit, O(max(piles) * n)
- key idea: hours needed only goes down as k goes up, so binary search on the answer k in [1, max(piles)]
- hours at speed k is sum of ceil(p / k), written as `(p + k - 1) // k` to stay in ints
- if it fits, k might be the answer so `hi = k`, otherwise `lo = k + 1`
- gotcha: upper bound is max(piles), at that speed every pile takes one hour and h >= n is guaranteed
- gotcha: lower bound is 1 not 0, otherwise division by zero
- same "binary search on the answer" pattern shows up in ship packages, split array largest sum

O(n log max(piles)) time, O(1) space.
