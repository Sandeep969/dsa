# dsa

Doing one DSA problem a day to stay sharp. Solutions are in Python.

I'm going topic by topic: arrays/hashing, two pointers, sliding window, stack, binary search,
linked lists, trees, tries, heaps, backtracking, graphs, DP, greedy, intervals, math, bits.
The full list I'm working through is in `roadmap.json` (144 problems).

I also do the LeetCode daily challenge, those go in `daily/`.

Each folder has `solution.py` (with a few test cases at the bottom) and `notes.md` with what I
want to remember when revising.

```
python3 scripts/dsa.py next      # next problem on the list
python3 scripts/dsa.py test      # run all solutions
python3 scripts/dsa.py progress  # update the table below
```

## Solved (46/144)

| # | Problem | Difficulty | Topic | Date |
|---|---|---|---|---|
| 46 | [Invert Binary Tree](046-invert-binary-tree/) | Easy | Trees | 2027-01-02 |
| 45 | [Reverse Nodes in k-Group](045-reverse-nodes-in-k-group/) | Hard | Linked List | 2027-01-01 |
| 44 | [Merge k Sorted Lists](044-merge-k-sorted-lists/) | Hard | Linked List | 2026-12-31 |
| 43 | [LRU Cache](043-lru-cache/) | Medium | Linked List | 2026-12-30 |
| 42 | [Find the Duplicate Number](042-find-the-duplicate-number/) | Medium | Linked List | 2026-12-29 |
| 41 | [Add Two Numbers](041-add-two-numbers/) | Medium | Linked List | 2026-12-28 |
| 40 | [Copy List with Random Pointer](040-copy-list-with-random-pointer/) | Medium | Linked List | 2026-12-27 |
| 39 | [Remove Nth Node From End of List](039-remove-nth-node-from-end-of-list/) | Medium | Linked List | 2026-12-26 |
| 38 | [Reorder List](038-reorder-list/) | Medium | Linked List | 2026-12-24 |
| 37 | [Linked List Cycle](037-linked-list-cycle/) | Easy | Linked List | 2026-12-23 |
| 36 | [Merge Two Sorted Lists](036-merge-two-sorted-lists/) | Easy | Linked List | 2026-12-22 |
| 35 | [Reverse Linked List](035-reverse-linked-list/) | Easy | Linked List | 2026-12-21 |
| 34 | [Median of Two Sorted Arrays](034-median-of-two-sorted-arrays/) | Hard | Binary Search | 2026-12-20 |
| 33 | [Time Based Key-Value Store](033-time-based-key-value-store/) | Medium | Binary Search | 2026-12-19 |
| 32 | [Search in Rotated Sorted Array](032-search-in-rotated-sorted-array/) | Medium | Binary Search | 2026-12-18 |
| 31 | [Find Minimum in Rotated Sorted Array](031-find-minimum-in-rotated-sorted-array/) | Medium | Binary Search | 2026-12-17 |
| 30 | [Koko Eating Bananas](030-koko-eating-bananas/) | Medium | Binary Search | 2026-12-16 |
| 29 | [Search a 2D Matrix](029-search-a-2d-matrix/) | Medium | Binary Search | 2026-12-15 |
| 28 | [Binary Search](028-binary-search/) | Easy | Binary Search | 2026-12-14 |
| 27 | [Largest Rectangle in Histogram](027-largest-rectangle-in-histogram/) | Hard | Stack | 2026-12-13 |
| 26 | [Car Fleet](026-car-fleet/) | Medium | Stack | 2026-12-12 |
| 25 | [Daily Temperatures](025-daily-temperatures/) | Medium | Stack | 2026-12-11 |
| 24 | [Generate Parentheses](024-generate-parentheses/) | Medium | Stack | 2026-12-10 |
| 23 | [Evaluate Reverse Polish Notation](023-evaluate-reverse-polish-notation/) | Medium | Stack | 2026-12-09 |
| 22 | [Min Stack](022-min-stack/) | Medium | Stack | 2026-12-08 |
| 21 | [Valid Parentheses](021-valid-parentheses/) | Easy | Stack | 2026-12-06 |
| 20 | [Sliding Window Maximum](020-sliding-window-maximum/) | Hard | Sliding Window | 2026-12-05 |
| 19 | [Minimum Window Substring](019-minimum-window-substring/) | Hard | Sliding Window | 2026-12-04 |
| 18 | [Permutation in String](018-permutation-in-string/) | Medium | Sliding Window | 2026-12-03 |
| 17 | [Longest Repeating Character Replacement](017-longest-repeating-character-replacement/) | Medium | Sliding Window | 2026-12-02 |
| 16 | [Longest Substring Without Repeating Characters](016-longest-substring-without-repeating-characters/) | Medium | Sliding Window | 2026-12-01 |
| 15 | [Best Time to Buy and Sell Stock](015-best-time-to-buy-and-sell-stock/) | Easy | Sliding Window | 2026-11-30 |
| 14 | [Trapping Rain Water](014-trapping-rain-water/) | Hard | Two Pointers | 2026-11-29 |
| 13 | [Container With Most Water](013-container-with-most-water/) | Medium | Two Pointers | 2026-11-28 |
| 12 | [3Sum](012-3sum/) | Medium | Two Pointers | 2026-11-27 |
| 11 | [Two Sum II - Input Array Is Sorted](011-two-sum-ii-input-array-is-sorted/) | Medium | Two Pointers | 2026-11-26 |
| 10 | [Valid Palindrome](010-valid-palindrome/) | Easy | Two Pointers | 2026-11-25 |
| 9 | [Longest Consecutive Sequence](009-longest-consecutive-sequence/) | Medium | Arrays & Hashing | 2026-11-24 |
| 8 | [Valid Sudoku](008-valid-sudoku/) | Medium | Arrays & Hashing | 2026-11-23 |
| 7 | [Product of Array Except Self](007-product-of-array-except-self/) | Medium | Arrays & Hashing | 2026-11-22 |
| 6 | [Top K Frequent Elements](006-top-k-frequent-elements/) | Medium | Arrays & Hashing | 2026-11-21 |
| 5 | [Group Anagrams](005-group-anagrams/) | Medium | Arrays & Hashing | 2026-11-20 |
| 4 | [Majority Element](004-majority-element/) | Easy | Arrays & Hashing | 2026-11-19 |
| 3 | [Valid Anagram](003-valid-anagram/) | Easy | Arrays & Hashing | 2026-11-18 |
| 2 | [Contains Duplicate](002-contains-duplicate/) | Easy | Arrays & Hashing | 2026-11-17 |
| 1 | [Two Sum](001-two-sum/) | Easy | Arrays & Hashing | 2026-11-16 |

## LeetCode daily (35)

| Date | Problem | Difficulty |
|---|---|---|
| 2027-01-02 | [1796. Second Largest Digit in a String](daily/2027-01-02-second-largest-digit-in-a-string/) | Easy |
| 2027-01-01 | [278. First Bad Version](daily/2027-01-01-first-bad-version/) | Easy |
| 2026-12-31 | [1791. Find Center of Star Graph](daily/2026-12-31-find-center-of-star-graph/) | Easy |
| 2026-12-30 | [2053. Kth Distinct String in an Array](daily/2026-12-30-kth-distinct-string-in-an-array/) | Easy |
| 2026-12-29 | [3530. Maximum Profit from Valid Topological Order in DAG](daily/2026-12-29-maximum-profit-from-valid-topological-order-in-dag/) | Hard |
| 2026-12-28 | [3964. Minimum Lights to Illuminate a Road](daily/2026-12-28-minimum-lights-to-illuminate-a-road/) | Medium |
| 2026-12-27 | [3894. Traffic Signal Color](daily/2026-12-27-traffic-signal-color/) | Easy |
| 2026-12-26 | [3842. Toggle Light Bulbs](daily/2026-12-26-toggle-light-bulbs/) | Easy |
| 2026-12-24 | [319. Bulb Switcher](daily/2026-12-24-bulb-switcher/) | Medium |
| 2026-12-23 | [2262. Total Appeal of A String](daily/2026-12-23-total-appeal-of-a-string/) | Hard |
| 2026-12-22 | [3545. Minimum Deletions for At Most K Distinct Characters](daily/2026-12-22-minimum-deletions-for-at-most-k-distinct-characters/) | Easy |
| 2026-12-21 | [2060. Check if an Original String Exists Given Two Encoded Strings](daily/2026-12-21-check-if-an-original-string-exists-given-two-encoded-strings/) | Hard |
| 2026-12-20 | [2104. Sum of Subarray Ranges](daily/2026-12-20-sum-of-subarray-ranges/) | Medium |
| 2026-12-19 | [1961. Check If String Is a Prefix of Array](daily/2026-12-19-check-if-string-is-a-prefix-of-array/) | Easy |
| 2026-12-18 | [3500. Minimum Cost to Divide Array Into Subarrays](daily/2026-12-18-minimum-cost-to-divide-array-into-subarrays/) | Hard |
| 2026-12-17 | [3872. Longest Arithmetic Sequence After Changing At Most One Element](daily/2026-12-17-longest-arithmetic-sequence-after-changing-at-most-one-element/) | Medium |
| 2026-12-16 | [3738. Longest Non-Decreasing Subarray After Replacing at Most One Element](daily/2026-12-16-longest-non-decreasing-subarray-after-replacing-at-most-one-element/) | Medium |
| 2026-12-15 | [1992. Find All Groups of Farmland](daily/2026-12-15-find-all-groups-of-farmland/) | Medium |
| 2026-12-14 | [2088. Count Fertile Pyramids in a Land](daily/2026-12-14-count-fertile-pyramids-in-a-land/) | Hard |
| 2026-12-13 | [1844. Replace All Digits with Characters](daily/2026-12-13-replace-all-digits-with-characters/) | Easy |
| 2026-12-12 | [3732. Maximum Product of Three Elements After One Replacement](daily/2026-12-12-maximum-product-of-three-elements-after-one-replacement/) | Medium |
| 2026-12-11 | [3983. Subsequence After One Replacement](daily/2026-12-11-subsequence-after-one-replacement/) | Medium |
| 2026-12-10 | [2295. Replace Elements in an Array](daily/2026-12-10-replace-elements-in-an-array/) | Medium |
| 2026-12-09 | [2301. Match Substring After Replacement](daily/2026-12-09-match-substring-after-replacement/) | Hard |
| 2026-12-08 | [2256. Minimum Average Difference](daily/2026-12-08-minimum-average-difference/) | Medium |
| 2026-12-06 | [2097. Valid Arrangement of Pairs](daily/2026-12-06-valid-arrangement-of-pairs/) | Hard |
| 2026-12-05 | [3561. Resulting String After Adjacent Removals](daily/2026-12-05-resulting-string-after-adjacent-removals/) | Medium |
| 2026-12-04 | [3884. First Matching Character From Both Ends](daily/2026-12-04-first-matching-character-from-both-ends/) | Easy |
| 2026-12-03 | [1203. Sort Items by Groups Respecting Dependencies](daily/2026-12-03-sort-items-by-groups-respecting-dependencies/) | Hard |
| 2026-12-02 | [1202. Smallest String With Swaps](daily/2026-12-02-smallest-string-with-swaps/) | Medium |
| 2026-12-01 | [1201. Ugly Number III](daily/2026-12-01-ugly-number-iii/) | Medium |
| 2026-11-30 | [1357. Apply Discount Every n Orders](daily/2026-11-30-apply-discount-every-n-orders/) | Medium |
| 2026-11-29 | [2076. Process Restricted Friend Requests](daily/2026-11-29-process-restricted-friend-requests/) | Hard |
| 2026-11-28 | [3947. Maximum Number of Items From Sale II](daily/2026-11-28-maximum-number-of-items-from-sale-ii/) | Medium |
| 2026-11-27 | [3946. Maximum Number of Items From Sale I](daily/2026-11-27-maximum-number-of-items-from-sale-i/) | Medium |
