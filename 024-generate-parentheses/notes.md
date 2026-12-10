# 24. Generate Parentheses (Medium)

https://leetcode.com/problems/generate-parentheses/

List every way to arrange n pairs of brackets so they are properly matched.

- brute force: generate all 2^(2n) strings of ( and ), keep the balanced ones, works but wastes almost everything
- key idea: build the string one char at a time and never let it go invalid, so nothing has to be thrown away
- track how many are opened and how many closed, add ( while opened < n, add ) while closed < opened
- that second rule is the whole trick, it is exactly "a prefix can never have more ) than ("
- stop when the string reaches length 2n, by construction it is already balanced
- gotcha: pop after each recursive call or the shared list leaks chars into siblings
- gotcha: joining the list at the leaf is cheaper than carrying strings around and concatenating
- the count comes out to the nth catalan number, 5 for n=3, 42 for n=5

O(catalan(n) * n) time since every leaf costs a join, O(n) extra space for the recursion and the buffer.
