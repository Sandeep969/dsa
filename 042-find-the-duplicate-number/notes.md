# 42. Find the Duplicate Number (Medium)

https://leetcode.com/problems/find-the-duplicate-number/

n + 1 numbers, all between 1 and n, one value repeats. Find it without changing the array and with constant extra space.

- brute force: compare every pair, O(n^2). a set is O(n) but uses extra space, sorting changes the array
- key idea: read the array as a linked list where index i points to nums[i]
- two indices holding the same value point to the same node, so that value is the start of a cycle
- then it's just floyd: slow/fast until they meet, restart one from 0, move both one step, they meet
  at the cycle start
- starting from index 0 is safe because no value is 0, so nothing points back to it
- gotcha: compare after moving, not before, since both pointers start at 0
- the duplicate can appear more than twice, still works

O(n) time, O(1) space.
