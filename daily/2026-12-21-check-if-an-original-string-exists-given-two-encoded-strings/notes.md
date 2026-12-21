# 2060. Check if an Original String Exists Given Two Encoded Strings (Hard)

https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/

Two strings where digit runs stand for that many unknown letters, decide if some plain string could produce both.

- brute force: expand every way to split each digit run and try all letters, blows up instantly
- key idea: walk both strings with pointers i, j and a diff = how many wildcard chars one side is ahead
- a digit run can be read as 1, 2 or 3 digit numbers (like "123" -> 1|2|3, 12|3, 1|23, 123), try each prefix as one number
- once both pointers sit on letters: if diff > 0 the s2 letter is eaten by s1's wildcards, diff < 0 the other way, diff == 0 the letters must match
- wildcards match each other for free, so no letter needs to be stored, just the count
- diff stays within about +-1000 since runs are at most 3 digits, memo on (i, j, diff) is small
- gotcha: at the end both pointers must be done and diff must be exactly 0
- checked against a brute force that enumerates actual decodings over {a, b} on tiny random inputs

O(n * m * D) states with D around 2000, each doing at most 3 branches.
