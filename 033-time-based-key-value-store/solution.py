# https://leetcode.com/problems/time-based-key-value-store/
import bisect
import random
from collections import defaultdict


class TimeMap:
    def __init__(self):
        # timestamps come in strictly increasing, so each list stays sorted
        self.times = defaultdict(list)
        self.vals = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.times[key].append(timestamp)
        self.vals[key].append(value)

    def get(self, key: str, timestamp: int) -> str:
        i = bisect.bisect_right(self.times[key], timestamp)
        return self.vals[key][i - 1] if i else ""


class Brute:
    def __init__(self):
        self.data = []

    def set(self, key, value, timestamp):
        self.data.append((key, value, timestamp))

    def get(self, key, timestamp):
        best, res = -1, ""
        for k, v, t in self.data:
            if k == key and best < t <= timestamp:
                best, res = t, v
        return res


if __name__ == "__main__":
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    assert tm.get("foo", 1) == "bar"
    assert tm.get("foo", 3) == "bar"
    tm.set("foo", "bar2", 4)
    assert tm.get("foo", 4) == "bar2"
    assert tm.get("foo", 5) == "bar2"
    assert tm.get("foo", 0) == ""
    assert tm.get("missing", 10) == ""
    for _ in range(200):
        a, b = TimeMap(), Brute()
        t = 0
        for _ in range(30):
            k = random.choice("abc")
            if random.random() < 0.5:
                t += random.randint(1, 3)
                v = str(random.randint(0, 99))
                a.set(k, v, t)
                b.set(k, v, t)
            else:
                q = random.randint(0, t + 2)
                assert a.get(k, q) == b.get(k, q)
    print("ok")
