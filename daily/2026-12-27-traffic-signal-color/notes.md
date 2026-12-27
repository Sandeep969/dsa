# 3894. Traffic Signal Color (Easy)

https://leetcode.com/problems/traffic-signal-color/

Map the seconds left on a signal to its color, or "Invalid" if no rule matches.

- nothing to optimize here, just an if chain
- green and orange are exact values (0 and 30), only red is a range
- gotcha: 1 to 29 is "Invalid", not green or orange
- red starts at 31 and includes 90, so test 29, 30, 31, 90, 91
- python's `30 < timer <= 90` reads the same as the rule

O(1) time, O(1) space.
