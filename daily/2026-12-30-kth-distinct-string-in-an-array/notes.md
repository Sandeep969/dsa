# 2053. Kth Distinct String in an Array (Easy)

https://leetcode.com/problems/kth-distinct-string-in-an-array/

Among the strings that show up exactly once, return the kth one in array order, or "" if there aren't enough.

- brute force: `arr.count(s)` for every string, O(n^2). fine for n = 1000 but no reason to
- count everything first, then walk the array again and tick k down on each string with count 1
- "distinct" here means appears once, not the set of different values, easy to misread
- needs two passes, on the first pass I can't know yet if a string repeats later
- walking `arr` keeps the order right without any sorting

O(n) time, O(n) space (strings are at most 5 chars).
