# 14. Trapping Rain Water (Hard)

https://leetcode.com/problems/trapping-rain-water/

Given bar heights, count how many units of water get stuck between the bars after rain.

- brute force: for each bar, water above it is min(max to the left, max to the right) minus its height, O(n^2)
- prefix max / suffix max arrays bring that to O(n) time but O(n) space
- key idea: two pointers. whichever side has the lower current bar, its water only depends on its own running max,
  because the other side is guaranteed to have a wall at least that tall
- so move the lower side inward, update its max, add max minus height
- gotcha: update the max before adding, so a new tallest bar adds 0 instead of going negative
- arrays with fewer than 3 bars or monotonic slopes trap nothing

O(n) time, O(1) space.
