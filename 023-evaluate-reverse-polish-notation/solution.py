# https://leetcode.com/problems/evaluate-reverse-polish-notation/

import operator


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            # python // floors, the problem wants truncation toward zero
            "/": lambda a, b: int(a / b),
        }
        stack = []
        for t in tokens:
            if t in ops:
                b = stack.pop()
                a = stack.pop()
                stack.append(ops[t](a, b))
            else:
                stack.append(int(t))
        return stack[-1]


if __name__ == "__main__":
    s = Solution()
    assert s.evalRPN(["2", "1", "+", "3", "*"]) == 9
    assert s.evalRPN(["4", "13", "5", "/", "+"]) == 6
    assert (
        s.evalRPN(
            ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]
        )
        == 22
    )
    assert s.evalRPN(["42"]) == 42
    assert s.evalRPN(["-7"]) == -7
    # truncation toward zero, not floor
    assert s.evalRPN(["7", "-3", "/"]) == -2
    assert s.evalRPN(["-7", "3", "/"]) == -2
    assert s.evalRPN(["0", "5", "-"]) == -5
    print("ok")
