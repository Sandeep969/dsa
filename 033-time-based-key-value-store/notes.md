# 33. Time Based Key-Value Store (Medium)

https://leetcode.com/problems/time-based-key-value-store/

Store values per key with timestamps, and get returns the value with the largest timestamp that is <= the asked one.

- brute force: keep every set in a list and scan on each get, O(n) per get
- key idea: set timestamps are strictly increasing, so appending keeps each key's list already sorted
- get is then just a binary search for the last timestamp <= query
- bisect_right gives the first index with time > query, the answer is one before it
- gotcha: if bisect_right returns 0 nothing is old enough, return ""
- kept times and values in two parallel lists so bisect works on plain ints
- missing key works for free with defaultdict (empty list, index 0)
- checked against the brute force with random set/get sequences

O(1) set, O(log n) get, O(n) space.
