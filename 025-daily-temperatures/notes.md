# 25. Daily Temperatures (Medium)

https://leetcode.com/problems/daily-temperatures/

For each day, how many days you have to wait until it gets warmer than that day, or 0 if it never does.

- brute force: for each day scan forward until you find a bigger temp, O(n^2) and 1e5 days makes that too slow
- key idea: monotonic stack of indexes whose temps decrease from bottom to top, each index waits there for its warmer day
- when today beats the temp on top of the stack, that day's answer is today's index minus its own, pop and keep checking
- one day can resolve a whole run of colder days behind it, that is where the saving comes from
- whatever is still on the stack at the end never got a warmer day, and those slots are already 0
- gotcha: push indexes, not temps, the answer is a gap between positions
- gotcha: strict < in the while, equal temps are not warmer, so ties stay on the stack
- every index is pushed once and popped at most once

O(n) time, O(n) space for the stack in the fully decreasing case.
