# 3842. Toggle Light Bulbs (Easy)

https://leetcode.com/problems/toggle-light-bulbs/

Each number flips that bulb. Return the bulbs still on, in sorted order.

- direct way: array of 101 booleans, flip on each number, then collect the true ones. already fine here
- same thing with a set: if the bulb is in the set remove it, otherwise add it
- xor with a one element set does exactly that toggle
- a bulb ends up on only if it shows up an odd number of times, so counting works too
- sets have no order, so sort at the end

O(n log n) time for the sort, O(n) space. The boolean array version is O(n + 100).
