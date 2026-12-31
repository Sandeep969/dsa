# 44. Merge k Sorted Lists (Hard)

https://leetcode.com/problems/merge-k-sorted-lists/

Given k linked lists that are each sorted, join them into one sorted list.

- brute force: dump every value into an array, sort, rebuild, O(N log N) and ignores that the lists are sorted
- merging one list after another works too but the early nodes get walked again and again, O(N * k)
- the next node is always one of the k current heads, so keep just those heads in a min heap
- pop the smallest, attach it to the tail, push its next node if there is one
- gotcha: equal values make python compare the nodes and crash, so put the list index in the tuple
- skip empty lists when building the heap
- the last node attached is the end of its own list, so its next is already None
- merging lists in pairs (like merge sort) gives the same time without a heap

O(N log k) time, O(k) space, N = total nodes.
