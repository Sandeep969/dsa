# 26. Car Fleet (Medium)

https://leetcode.com/problems/car-fleet/

Cars on a one lane road all driving to the same finish line, nobody can overtake, so a faster car stuck behind a slower one joins it and they arrive together. Count how many groups arrive.

- brute force: simulate time steps and keep clamping each car's position to the car ahead, slow and fiddly with the fractions
- key idea: forget positions over time, just look at how long each car needs on its own, (target - pos) / speed
- walk the cars from the one nearest the finish backwards, a car that needs less time than the fleet ahead will catch it and inherit the fleet's slower time
- so keep a stack of fleet arrival times and only push when a car needs strictly more time than the current top, that car is slow enough to stay its own fleet
- the answer is just the stack size, each entry is one group crossing the line
- gotcha: sort by position descending, sorting by speed or input order gives nonsense
- gotcha: strict > on the comparison, a car arriving at exactly the same moment has caught up and counts as merged
- gotcha: use real division, integer division rounds two different times into one and merges fleets that never meet
- the stack never really needs the old entries, a single running max of time works too, the stack just makes the merging obvious

O(n log n) time from the sort, O(n) space.
