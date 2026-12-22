# 3545. Minimum Deletions for At Most K Distinct Characters (Easy)

https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

Remove as few characters as possible so the string uses no more than k different letters.

- brute force: try every set of k letters to keep and count everything else
- a letter only stops counting as distinct once all its copies are gone, so deleting some of them is wasted
- key idea: greedy, keep the k most frequent letters and delete the rest
- sort the counts descending, the answer is the sum of everything after the first k
- if there are k or fewer distinct letters the slice is empty and the sum is 0, no special case
- order of characters in the string doesn't matter at all, only the counts

O(n + d log d) time for d distinct letters (at most 26), O(d) space.
