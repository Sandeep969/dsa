# 41. Add Two Numbers (Medium)

https://leetcode.com/problems/add-two-numbers/

Two numbers are stored as linked lists with the lowest digit first, return their sum in the same format.

- brute force: turn both lists into ints, add, build a list back. works in python but would overflow
  in most languages
- lowest digit first is actually handy, it's the order you add by hand anyway
- walk both lists together, sum the digits plus carry, new node gets `sum % 10`, carry is `sum // 10`
- looping while `l1 or l2 or carry` handles different lengths and the last carry in one place
- gotcha: forgetting the final carry, 5 + 5 needs an extra node
- dummy head so the first node isn't a special case

O(max(m, n)) time, O(1) extra space besides the output list.
