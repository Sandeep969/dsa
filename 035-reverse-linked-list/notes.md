# 35. Reverse Linked List (Easy)

https://leetcode.com/problems/reverse-linked-list/

Flip a singly linked list so it runs backwards and return the new head.

- brute force: dump values into a list, rebuild backwards, O(n) extra space
- key idea: walk once keeping prev, and point each node's next back at prev
- grab head.next before overwriting it, otherwise the rest of the list is lost
- the python tuple assignment does all three moves at once, order on the left side matters
- empty list and single node just fall through and return prev / head
- recursive version: reverse the tail first, then hook head behind its old next and cut head.next
- recursion is O(n) stack, would hit the recursion limit on the 5000 node max only if the limit is low

O(n) time, O(1) space iterative.
