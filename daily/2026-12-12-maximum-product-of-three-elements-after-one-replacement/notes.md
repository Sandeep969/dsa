# 3732. Maximum Product of Three Elements After One Replacement (Medium)

https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/

You have to overwrite exactly one slot of the array with any value up to 1e5 either way, then pick three positions and multiply them, as big as you can get.

- brute force: try every index to overwrite, every value, every triple, fine for tiny arrays and hopeless for 1e5
- first thought was the usual max product of three plus some case work on signs, but the replacement makes it much simpler
- key idea: you should always spend the replacement on one of the three factors, since 1e5 is as large as any value already in the array, a fresh 1e5 is never worse than keeping whatever was there
- so keep the two entries with the biggest absolute value, then set a third slot to +1e5 or -1e5 to make the sign come out positive
- answer is just abs(a) * abs(b) * 1e5 for the top two absolute values, one pass, no sorting and no sign cases
- the replacement is forced but never hurts, there is always a spare index to burn because the array has at least three entries
- gotcha: rank by absolute value, not by value, two big negatives are a great pair
- gotcha: all zeros or only one nonzero entry gives 0, and the formula already returns that, no special case
- gotcha: the argument leans on values and the replacement sharing the same 1e5 bound, shrink the replacement range and an untouched triple could win instead
- sanity check that tripped me up: [-3,4,0,-4] keeps the pair 4 and -4 for 1600000, far past the 48 you get from leaving the array alone

O(n) time, O(1) space.
