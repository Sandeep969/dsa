# 2301. Match Substring After Replacement (Hard)

https://leetcode.com/problems/match-substring-after-replacement/

Check whether sub can appear somewhere in s if each of its characters is either kept or swapped once for an allowed replacement.

- brute force: slide sub over every window of s and compare position by position with a set of allowed pairs, O(n * m) which is 25m comparisons at the limits
- key idea: each position of sub accepts a small set of characters, so this is pattern matching with character classes
- build mask[c] = bitmask of the positions of sub that accept c, itself plus its replacements
- then shift-and: state = ((state << 1) | 1) & mask[c] for each character of s, a set bit at m - 1 means a full match ended here
- python big ints do the m bits per step in machine words, so the scan is roughly n * m / 64
- gotcha: mappings are directed, old to new only, and never the other way
- gotcha: each character of sub is replaced at most once, which just means positions are independent, no global budget to track
- gotcha: duplicate mappings show up, dedupe into sets or the masks get built twice for nothing
- letters are case sensitive and digits count, so keep the mask keyed by the raw character

O(n * m / 64) time, O(m + 62) space for the masks.
