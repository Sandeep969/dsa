# https://leetcode.com/problems/resulting-string-after-adjacent-removals/
class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for ch in s:
            if st and (ord(st[-1]) - ord(ch)) % 26 in (1, 25):
                st.pop()
            else:
                st.append(ch)
        return "".join(st)


def brute(s):
    while True:
        for i in range(len(s) - 1):
            if (ord(s[i]) - ord(s[i + 1])) % 26 in (1, 25):
                s = s[:i] + s[i + 2:]
                break
        else:
            return s


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.resultingString("abc") == "c"
    assert s.resultingString("adcb") == ""
    assert s.resultingString("zadb") == "db"
    assert s.resultingString("a") == "a"
    assert s.resultingString("ab") == ""
    assert s.resultingString("az") == ""
    assert s.resultingString("aa") == "aa"
    for _ in range(300):
        t = "".join(random.choice("abcz") for _ in range(random.randint(1, 12)))
        assert s.resultingString(t) == brute(t), t
    print("ok")
