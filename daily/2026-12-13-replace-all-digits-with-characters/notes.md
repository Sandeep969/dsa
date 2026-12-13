# 1844. Replace All Digits with Characters (Easy)

https://leetcode.com/problems/replace-all-digits-with-characters/

The string alternates letter, digit, letter, digit, and each digit has to become the letter you land on by stepping that many places forward from the letter just before it.

- walk the odd indices and rewrite each one, nothing clever needed
- key idea: stepping forward in the alphabet is just arithmetic on the code point, `chr(ord(prev) + d)`
- read the previous letter from the original string, not from the output, though here it makes no difference since even indices are never touched
- build a list and join at the end, python strings are immutable so patching in place would be quadratic
- gotcha: the digit is a character, `int()` it first or you are adding code points and land in the wrong place
- gotcha: a digit of 0 leaves the letter as it is, which is the expected answer and not a no op to skip
- gotcha: the last character can be a letter with no digit after it, the odd index range handles that on its own
- the problem promises the shift never runs past z, so no wrapping or clamping

O(n) time, O(n) space for the output.
