# https://leetcode.com/problems/lru-cache/


class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.map = {}  # key -> node
        # dummy ends: head.next is the oldest, tail.prev is the newest
        self.head, self.tail = Node(), Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _append(self, node):
        last = self.tail.prev
        last.next = node
        node.prev = last
        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1
        node = self.map[key]
        self._remove(node)
        self._append(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            self._remove(self.map[key])
        node = Node(key, value)
        self.map[key] = node
        self._append(node)
        if len(self.map) > self.cap:
            oldest = self.head.next
            self._remove(oldest)
            del self.map[oldest.key]


class Brute:
    def __init__(self, capacity):
        self.cap = capacity
        self.items = []  # (key, value), oldest first

    def get(self, key):
        for i, (k, v) in enumerate(self.items):
            if k == key:
                self.items.append(self.items.pop(i))
                return v
        return -1

    def put(self, key, value):
        self.items = [(k, v) for k, v in self.items if k != key]
        self.items.append((key, value))
        self.items = self.items[-self.cap:]


if __name__ == "__main__":
    import random

    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)  # evicts 2
    assert c.get(2) == -1
    c.put(4, 4)  # evicts 1
    assert c.get(1) == -1
    assert c.get(3) == 3
    assert c.get(4) == 4

    c = LRUCache(1)
    assert c.get(5) == -1
    c.put(5, 1)
    c.put(5, 2)  # overwrite, nothing evicted
    assert c.get(5) == 2

    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    c.put(1, 10)  # updating also makes it recent
    c.put(3, 3)
    assert (c.get(1), c.get(2)) == (10, -1)

    random.seed(1)
    for _ in range(200):
        cap = random.randint(1, 4)
        a, b = LRUCache(cap), Brute(cap)
        for _ in range(50):
            k = random.randint(0, 6)
            if random.random() < 0.5:
                assert a.get(k) == b.get(k)
            else:
                v = random.randint(0, 99)
                a.put(k, v)
                b.put(k, v)
    print("ok")
