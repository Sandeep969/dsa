# https://leetcode.com/problems/generate-parentheses/

from itertools import product


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        cur = []

        def build(opened: int, closed: int) -> None:
            if len(cur) == 2 * n:
                res.append("".join(cur))
                return
            if opened < n:
                cur.append("(")
                build(opened + 1, closed)
                cur.pop()
            # only close what is already open, that keeps every prefix valid
            if closed < opened:
                cur.append(")")
                build(opened, closed + 1)
                cur.pop()

        build(0, 0)
        return res


def brute(n: int) -> list[str]:
    def valid(s: str) -> bool:
        bal = 0
        for c in s:
            bal += 1 if c == "(" else -1
            if bal < 0:
                return False
        return bal == 0

    return sorted("".join(p) for p in product("()", repeat=2 * n) if valid("".join(p)))


if __name__ == "__main__":
    s = Solution()
    assert s.generateParenthesis(1) == ["()"]
    assert s.generateParenthesis(2) == ["(())", "()()"]
    assert s.generateParenthesis(3) == [
        "((()))",
        "(()())",
        "(())()",
        "()(())",
        "()()()",
    ]
    # catalan numbers
    assert [len(s.generateParenthesis(k)) for k in range(1, 7)] == [1, 2, 5, 14, 42, 132]
    assert len(set(s.generateParenthesis(5))) == 42
    for k in range(1, 7):
        assert sorted(s.generateParenthesis(k)) == brute(k)
    print("ok")
