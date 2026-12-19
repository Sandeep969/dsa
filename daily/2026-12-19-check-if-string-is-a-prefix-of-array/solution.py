# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
from typing import List


class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        i = 0
        for w in words:
            if s[i:i + len(w)] != w:
                return False
            i += len(w)
            if i == len(s):
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.isPrefixString("iloveleetcode", ["i", "love", "leetcode", "apples"])
    assert not sol.isPrefixString("iloveleetcode", ["apples", "i", "love", "leetcode"])
    # s ends in the middle of a word
    assert not sol.isPrefixString("ilovele", ["i", "love", "leetcode"])
    # words run out before s does
    assert not sol.isPrefixString("abcd", ["a", "bc"])
    assert sol.isPrefixString("a", ["a"])
    assert sol.isPrefixString("aa", ["a", "a", "a"])
    assert not sol.isPrefixString("a", ["aa"])
    print("ok")
