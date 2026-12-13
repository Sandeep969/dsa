# https://leetcode.com/problems/replace-all-digits-with-characters/


class Solution:
    def replaceDigits(self, s: str) -> str:
        out = list(s)
        for i in range(1, len(s), 2):
            out[i] = chr(ord(s[i - 1]) + int(s[i]))  # shift the letter on the left
        return "".join(out)


if __name__ == "__main__":
    s = Solution()
    assert s.replaceDigits("a1c1e1") == "abcdef"
    assert s.replaceDigits("a1b2c3d4e") == "abbdcfdhe"
    assert s.replaceDigits("a") == "a"
    assert s.replaceDigits("a0") == "aa"
    assert s.replaceDigits("y1") == "yz"
    assert s.replaceDigits("a9") == "aj"
    assert s.replaceDigits("a1b1") == "abbc"
    assert s.replaceDigits("p0q0") == "ppqq"
    print("ok")
