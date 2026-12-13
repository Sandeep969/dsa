# 27. Largest Rectangle in Histogram (Hard)

https://leetcode.com/problems/largest-rectangle-in-histogram/

Bars of various heights standing side by side, find the biggest axis aligned rectangle you can fit inside them.

- brute force: for each bar treat it as the limiting height and widen left and right while the neighbours are at least that tall, O(n^2)
- key idea: a bar only stops being usable once a shorter bar shows up, so keep a stack of indices whose heights increase
- when the new height is lower, pop everything taller and settle each popped bar right there, its rectangle ends at the current index and starts just after whatever is left below it on the stack
- width is `i - (stack[-1] + 1)`, and if the stack went empty the bar reached all the way to index 0
- a sentinel height of 0 after the last bar drains the stack so nothing needs a second loop
- gotcha: the left edge comes from the stack, not from the popped index, the popped bar may extend far to the left over taller bars
- gotcha: popping on `>=` rather than `>` is fine, equal bars get settled with a short width and the last one of the run picks up the full span
- gotcha: zero heights are real entries, they clear the stack and act as walls
- same shape as trapping rain water and daily temperatures, every index enters and leaves the stack once

O(n) time, O(n) space.
