# 23. Evaluate Reverse Polish Notation (Medium)

https://leetcode.com/problems/evaluate-reverse-polish-notation/

Walk a postfix expression and return its value, where every operator eats the two numbers before it.

- brute force: repeatedly scan for the first operator, collapse it, rebuild the list, O(n^2) and fiddly
- key idea: postfix needs no precedence rules, a stack is the whole algorithm
- push numbers, and on an operator pop two and push the result back
- gotcha: order matters for - and /, the first pop is the right operand
- gotcha: division truncates toward zero, so a // b is wrong for negatives, int(a / b) is what you want
- gotcha: a token like "-7" is a number, not the minus operator, check membership in the op table first
- the input is always a valid expression, so the stack ends with exactly one value

O(n) time, O(n) space for the stack.
