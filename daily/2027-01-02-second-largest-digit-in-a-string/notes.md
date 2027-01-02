# 1796. Second Largest Digit in a String (Easy)

https://leetcode.com/problems/second-largest-digit-in-a-string/

Find the second biggest distinct digit in a string of letters and digits, or -1 if there isn't one.

- simple way: put the digits in a set, sort, take the second from the end. at most 10 digits so
  it's fine too
- one pass: keep `first` and `second`, both start at -1
- bigger than first: first moves down to second. strictly between them: replace second
- gotcha: duplicates of the max must not count, so the check is `d < first`, not `<=`
- starting at -1 means the "not found" case needs no extra code, and 0 still works as an answer

O(n) time, O(1) space.
