# https://leetcode.com/problems/replace-elements-in-an-array/

import random


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        res = list(nums)
        pos = {v: i for i, v in enumerate(res)}
        for a, b in operations:
            i = pos.pop(a)
            res[i] = b
            pos[b] = i
        return res


def brute(nums: list[int], operations: list[list[int]]) -> list[int]:
    res = list(nums)
    for a, b in operations:
        res[res.index(a)] = b
    return res


if __name__ == "__main__":
    s = Solution()
    assert s.arrayChange([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]]) == [3, 2, 7, 1]
    assert s.arrayChange([1, 2], [[1, 3], [2, 1], [3, 2]]) == [2, 1]
    assert s.arrayChange([5], [[5, 9]]) == [9]
    # same slot moved over and over
    assert s.arrayChange([1, 2], [[1, 3], [3, 4], [4, 5]]) == [5, 2]
    # a value freed by one op can be reused by a later one
    assert s.arrayChange([1, 2, 3], [[2, 9], [9, 2], [1, 8]]) == [8, 2, 3]

    random.seed(0)
    for _ in range(300):
        n = random.randint(1, 6)
        nums = random.sample(range(1, 20), n)
        live = set(nums)
        free = [x for x in range(1, 40) if x not in live]
        ops = []
        for _ in range(random.randint(1, 8)):
            a = random.choice(sorted(live))
            b = free.pop(random.randrange(len(free)))
            ops.append([a, b])
            live.discard(a)
            live.add(b)
            free.append(a)
        assert s.arrayChange(nums, ops) == brute(nums, ops)
    print("ok")
