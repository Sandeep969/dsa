# 3964. Minimum Lights to Illuminate a Road (Medium)

https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/

Some positions already have bulbs with different ranges. Add the fewest range-1 bulbs so nothing stays dark.

- brute force: try every set of spots for new bulbs, exponential
- first find what's already lit: difference array, +1 at the left end of each bulb's range, -1 just past
  the right end, running sum > 0 means lit
- then greedy from the left: the first dark position i has to be covered by something, and a bulb at
  i + 1 covers i while reaching furthest right (up to i + 2)
- so count one bulb, skip to i + 3, repeat
- gotcha: if i is the last position there is no i + 1, but putting the bulb at i works, count is the same
- same as summing ceil(len / 3) over dark segments: a working bulb lights at least 3 in a row, so a new
  bulb can't help two separate dark segments
- checked against a brute force on small random inputs

O(n) time, O(n) space.
