# 2262. Total Appeal of A String (Hard)

https://leetcode.com/problems/total-appeal-of-a-string/

Add up the number of distinct characters over every substring.

- brute force: go through all substrings with a running set, O(n^2), too slow for 1e5
- key idea: track `cur`, the total appeal of all substrings ending at i
- adding s[i] extends every substring ending at i-1 and starts a new one
- it only adds 1 to the ones that don't have s[i] yet, meaning they start after its last position
- that is `i - last[c]` substrings, the new single char one included
- use -1 for a char not seen before, then all i + 1 starts count
- same thing from the other side: each index i is the last copy of its char in `(i - last) * (n - i)` substrings
- checked against brute force on small random strings

O(n) time, O(26) space.
