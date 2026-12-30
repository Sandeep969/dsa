# https://leetcode.com/problems/kth-distinct-string-in-an-array/
from collections import Counter
from typing import List


class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        cnt = Counter(arr)
        for s in arr:
            if cnt[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""


if __name__ == "__main__":
    s = Solution()
    assert s.kthDistinct(["d", "b", "c", "b", "c", "a"], 2) == "a"
    assert s.kthDistinct(["aaa", "aa", "a"], 1) == "aaa"
    assert s.kthDistinct(["a", "b", "a"], 3) == ""
    assert s.kthDistinct(["a", "b", "a"], 1) == "b"
    assert s.kthDistinct(["x"], 1) == "x"
    assert s.kthDistinct(["x", "x"], 1) == ""      # nothing is unique
    assert s.kthDistinct(["c", "b", "a"], 3) == "a"  # array order, not sorted
    print("ok")
