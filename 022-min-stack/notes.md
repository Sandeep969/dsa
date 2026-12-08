# 22. Min Stack (Medium)

https://leetcode.com/problems/min-stack/

Build a stack that also hands back its smallest element at any time, all four operations in constant time.

- brute force: keep a plain list and scan it on every getMin, O(n) per call
- key idea: the minimum only depends on what is currently in the stack, so store it alongside each value
- push stores (val, min(val, previous min)), so popping throws away the stale min for free
- the alternative is a second stack holding the running minimums, same idea with more bookkeeping
- gotcha: with the two stack version you have to push a duplicate when the new value equals the current min, otherwise pop loses it
- gotcha: empty stack has no min, the problem promises top/getMin/pop are only called on a non empty stack
- negatives and repeats are fine, min handles both

O(1) time for every operation, O(n) space.
