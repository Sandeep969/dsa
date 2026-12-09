# https://leetcode.com/problems/match-substring-after-replacement/

import random
from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m = len(sub)
        if m > len(s):
            return False

        allowed = defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)

        # mask[c] has bit i set when sub[i] can become c
        mask = defaultdict(int)
        for i, c in enumerate(sub):
            bit = 1 << i
            mask[c] |= bit
            for other in allowed[c]:
                mask[other] |= bit

        # shift-and: state bit i means sub[:i + 1] matches the window ending here
        state = 0
        done = 1 << (m - 1)
        for c in s:
            state = ((state << 1) | 1) & mask[c]
            if state & done:
                return True
        return False


def brute(s: str, sub: str, mappings: list[list[str]]) -> bool:
    pairs = {(old, new) for old, new in mappings}
    m = len(sub)
    for i in range(len(s) - m + 1):
        if all(a == b or (a, b) in pairs for a, b in zip(sub, s[i : i + m])):
            return True
    return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.matchReplacement("fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]])
    assert not sol.matchReplacement("fooleetbar", "f00l", [["o", "0"]])
    assert sol.matchReplacement(
        "Fool33tbaR", "leetd", [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]]
    )
    assert sol.matchReplacement("abc", "abc", [])
    assert not sol.matchReplacement("abc", "abcd", [])
    # replacements only go one way
    assert not sol.matchReplacement("0", "o", [["0", "o"]])
    assert sol.matchReplacement("xyzab", "ab", [])
    assert not sol.matchReplacement("aaaa", "b", [])

    alphabet = "abc012"
    for _ in range(2000):
        s = "".join(random.choice(alphabet) for _ in range(random.randint(1, 8)))
        sub = "".join(random.choice(alphabet) for _ in range(random.randint(1, 4)))
        mappings = [
            [a, b]
            for a in alphabet
            for b in alphabet
            if a != b and random.random() < 0.15
        ]
        assert sol.matchReplacement(s, sub, mappings) == brute(s, sub, mappings)
    print("ok")
