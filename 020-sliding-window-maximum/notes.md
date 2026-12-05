# 20. Sliding Window Maximum (Hard)

https://leetcode.com/problems/sliding-window-maximum/

Given an array and a window size k, return the max of every window of length k as it slides across.

- brute force: take max of each window with a slice, O(n * k)
- key idea: monotonic deque of indexes, values decreasing from front to back
- when a new value comes in, pop everything smaller or equal from the back, they can never be the max again
- the front is the answer for the current window, pop it once its index falls out of the window
- gotcha: store indexes not values, otherwise you cannot tell when the front has expired
- gotcha: only start recording answers once the first full window is formed (i >= k - 1)

O(n) time, O(k) space for the deque.
