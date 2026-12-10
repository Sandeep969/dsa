# 2295. Replace Elements in an Array (Medium)

https://leetcode.com/problems/replace-elements-in-an-array/

Apply a list of "swap this value for that one" edits to an array of distinct numbers and return what is left.

- brute force: for each op do nums.index(a) and overwrite it, O(n*m) which blows up at 1e5 each
- key idea: the values stay distinct the whole time, so a value -> index dict is always unambiguous
- each op is then a pop of the old key and a write of the new one, O(1)
- gotcha: an op can target a value an earlier op just created, so the dict has to be updated as you go, not built once
- gotcha: a value that gets replaced is free again and may come back later, so pop the old key instead of leaving it
- the array itself only ever gets single-slot writes, no shifting
- the guarantees (a exists, b does not) mean no validation is needed, but popping keeps the dict honest anyway

O(n + m) time, O(n) space for the index map.
