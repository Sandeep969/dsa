# https://leetcode.com/problems/daily-temperatures/


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        res = [0] * len(temperatures)
        stack = []  # indexes, temps decreasing from bottom to top
        for i, t in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < t:
                j = stack.pop()
                res[j] = i - j
            stack.append(i)
        return res


def brute(temps):
    out = []
    for i, t in enumerate(temps):
        out.append(next((j - i for j in range(i + 1, len(temps)) if temps[j] > t), 0))
    return out


if __name__ == "__main__":
    import random

    s = Solution()
    assert s.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert s.dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert s.dailyTemperatures([30, 60, 90]) == [1, 1, 0]
    assert s.dailyTemperatures([90, 80, 70]) == [0, 0, 0]
    assert s.dailyTemperatures([50]) == [0]
    assert s.dailyTemperatures([50, 50, 50]) == [0, 0, 0]
    assert s.dailyTemperatures([30, 30, 40]) == [2, 1, 0]
    for _ in range(300):
        temps = [random.randint(30, 40) for _ in range(random.randint(1, 15))]
        assert s.dailyTemperatures(temps) == brute(temps), temps
    print("ok")
