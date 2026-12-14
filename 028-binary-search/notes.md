# 28. Binary Search (Easy)

https://leetcode.com/problems/binary-search/

Find where a value sits in a sorted array of distinct numbers, or report that it is not there.

- brute force: walk the array and compare each element, O(n), ignores the fact that it is sorted
- key idea: keep a window that still could hold the target, look at its middle, and throw away the half that cannot contain it
- using an inclusive `[lo, hi]` window, the loop runs while `lo <= hi` so a window of one element still gets checked
- `mid = (lo + hi) // 2` is safe in python, no overflow to worry about unlike c++ or java
- gotcha: move past mid with `lo = mid + 1` / `hi = mid - 1`, assigning `lo = mid` leaves the window the same size and spins forever
- gotcha: an empty window means the target is absent, return -1 rather than the insertion point
- each step halves the search space, so around log2(n) comparisons for 10^4 elements that is about 14
- good base to have down, the same window logic shows up again in rotated arrays and in search on answer problems

O(log n) time, O(1) space.
