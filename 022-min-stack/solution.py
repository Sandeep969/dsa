# https://leetcode.com/problems/min-stack/


class MinStack:
    def __init__(self):
        # each entry is (value, min of the stack up to and including it)
        self.stack = []

    def push(self, val: int) -> None:
        cur = val if not self.stack else min(val, self.stack[-1][1])
        self.stack.append((val, cur))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]


if __name__ == "__main__":
    st = MinStack()
    st.push(-2)
    st.push(0)
    st.push(-3)
    assert st.getMin() == -3
    st.pop()
    assert st.top() == 0
    assert st.getMin() == -2

    one = MinStack()
    one.push(5)
    assert one.top() == 5
    assert one.getMin() == 5
    one.pop()
    assert one.stack == []

    dup = MinStack()
    for v in [2, 1, 1, 2]:
        dup.push(v)
    assert dup.getMin() == 1
    dup.pop()
    assert dup.getMin() == 1
    dup.pop()
    assert dup.getMin() == 1
    dup.pop()
    assert dup.getMin() == 2

    inc = MinStack()
    for v in [1, 2, 3]:
        inc.push(v)
    assert inc.getMin() == 1
    inc.pop()
    assert inc.getMin() == 1

    dec = MinStack()
    for v in [3, 2, 1]:
        dec.push(v)
    assert dec.getMin() == 1
    dec.pop()
    assert dec.getMin() == 2
    assert dec.top() == 2
    print("ok")
