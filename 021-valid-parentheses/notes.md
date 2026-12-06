# 21. Valid Parentheses (Easy)

https://leetcode.com/problems/valid-parentheses/

Given a string of only brackets, say whether every bracket is closed by the matching type in the right order.

- brute force: repeatedly delete "()", "[]", "{}" from the string until nothing changes, valid if empty, O(n^2)
- key idea: a stack, push openers, and on a closer the top must be its matching opener
- map closer to opener so the check is one lookup instead of a pile of ifs
- gotcha: a closer with an empty stack is already invalid, do not pop blindly
- gotcha: leftover openers at the end mean invalid too, so return `not stack` and not just True
- odd length can never be valid, falls out of the logic anyway

O(n) time, O(n) space for the stack in the worst case (all openers).
