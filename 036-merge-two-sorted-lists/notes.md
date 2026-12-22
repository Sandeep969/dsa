# 36. Merge Two Sorted Lists (Easy)

https://leetcode.com/problems/merge-two-sorted-lists/

Splice two sorted linked lists into one sorted list and return its head.

- brute force: collect all values, sort, build a new list, O((n + m) log(n + m)) and extra space
- key idea: same as the merge step in merge sort, keep taking the smaller of the two front nodes
- dummy node in front means no special case for picking the first head
- when one list runs out, just attach the rest of the other, it is already sorted
- `list1 or list2` covers both leftovers and the case where both are empty
- use <= so ties come from list1 first, keeps the merge stable
- nodes are relinked, not copied, so the input lists are gone afterwards

O(n + m) time, O(1) space.
