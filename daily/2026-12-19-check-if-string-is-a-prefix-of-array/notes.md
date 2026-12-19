# 1961. Check If String Is a Prefix of Array (Easy)

https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/

Check whether s is exactly the concatenation of the first k words for some k >= 1.

- brute force: build the running concatenation and compare with s after each word, fine here but makes new strings every step
- key idea: walk s with a pointer and check each word matches the next slice
- return true the moment the pointer lands exactly on len(s)
- gotcha: s ending in the middle of a word is false, the slice compare catches that since the slice comes out shorter
- gotcha: running out of words before s is used up is also false
- no need to look at words after s is matched

O(len(s)) time, O(1) extra space besides the slices.
