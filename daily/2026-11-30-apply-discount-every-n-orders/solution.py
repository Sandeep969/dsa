# https://leetcode.com/problems/apply-discount-every-n-orders/
from typing import List


class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.price = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.count += 1
        bill = sum(self.price[p] * a for p, a in zip(product, amount))
        if self.count % self.n == 0:
            return bill * (100 - self.discount) / 100
        return float(bill)


if __name__ == "__main__":
    c = Cashier(3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100])
    calls = [
        ([1, 2], [1, 2]), ([3, 7], [10, 10]), ([1, 2, 3, 4, 5, 6, 7], [1] * 7),
        ([4], [10]), ([7, 3], [10, 10]), ([7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]),
        ([2, 3, 5], [5, 3, 2]),
    ]
    want = [500.0, 4000.0, 800.0, 4000.0, 4000.0, 7350.0, 2500.0]
    got = [c.getBill(p, a) for p, a in calls]
    assert all(abs(g - w) < 1e-5 for g, w in zip(got, want)), got

    # n = 1 means everyone gets the discount
    c = Cashier(1, 10, [1], [100])
    assert abs(c.getBill([1], [3]) - 270.0) < 1e-5
    assert abs(c.getBill([1], [1]) - 90.0) < 1e-5

    # 100% off makes it free, 0% changes nothing
    c = Cashier(2, 100, [5], [7])
    assert c.getBill([5], [2]) == 14.0
    assert c.getBill([5], [2]) == 0.0
    c = Cashier(1, 0, [5], [7])
    assert c.getBill([5], [3]) == 21.0

    # odd discount keeps fractional result
    c = Cashier(1, 33, [1], [1])
    assert abs(c.getBill([1], [1]) - 0.67) < 1e-5
    print("ok")
