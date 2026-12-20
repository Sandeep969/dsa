# 34. Median of Two Sorted Arrays (Hard)

https://leetcode.com/problems/median-of-two-sorted-arrays/

Two sorted arrays, return the median of everything combined in O(log(m + n)).

- brute force: merge them (or just sort the concat) and pick the middle, O(m + n)
- key idea: binary search on how many elements the left half takes from the shorter array
- if we take i from a then we take j = half - i from b, where half = (m + n + 1) // 2
- the split is right when a[i-1] <= b[j] and b[j-1] <= a[i]
- if a[i-1] is too big move i left, otherwise move i right
- odd total: median is max of the two left sides, even: average of max left and min right
- gotcha: search the shorter array so j never goes negative
- gotcha: use -inf / inf for empty sides at the edges, saves a pile of if checks
- checked against a sort-based brute force on random small arrays

O(log(min(m, n))) time, O(1) space.
