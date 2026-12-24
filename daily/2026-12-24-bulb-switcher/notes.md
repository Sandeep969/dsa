# 319. Bulb Switcher (Medium)

https://leetcode.com/problems/bulb-switcher/

n bulbs start off, round i flips every i-th bulb. Count how many are on after n rounds.

- brute force: simulate every round, O(n log n), too slow for n = 10^9
- bulb k gets flipped once for each divisor of k, so it ends up on only if k has an odd number of divisors
- divisors come in pairs (d, k / d), the only time a pair collapses is when d * d = k
- so the bulbs left on are exactly the perfect squares, and there are floor(sqrt(n)) of them up to n
- use `isqrt` instead of `int(n ** 0.5)` to avoid float rounding
- checked against the simulation for small n

O(1) time, O(1) space.
