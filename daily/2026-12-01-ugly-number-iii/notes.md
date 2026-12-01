# 1201. Ugly Number III (Medium)

https://leetcode.com/problems/ugly-number-iii/

Find the nth positive integer that is divisible by at least one of three given numbers.

- brute force: walk x = 1, 2, 3... and count the divisible ones, way too slow when the answer is around 2e9
- key idea: the count of ugly numbers up to x is monotonic, so binary search the smallest x where count(x) >= n
- count(x) uses inclusion exclusion: add multiples of a, b, c, subtract pairwise lcms, add the triple lcm
- gotcha: the pairwise and triple products can overflow in other languages, python is fine but lcm via a*b // gcd is still the right way
- gotcha: the upper bound is 2e9 from the constraints, so the search range is small in log terms

O(log(2e9) * 1) time, O(1) space.
