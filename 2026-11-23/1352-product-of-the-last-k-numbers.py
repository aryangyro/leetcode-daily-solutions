# LeetCode 1352 - Product of the Last K Numbers (Medium)
# Daily Challenge 2026-11-23
# Idea: keep a prefix-product list starting with 1. add() appends the
# running product, getProduct(k) divides the last prefix by the one k
# steps back. A 0 resets the list to [1], so a query reaching past the
# reset (k >= len) must include that 0 and returns 0.
class ProductOfNumbers:
    def __init__(self):
        self.pre = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.pre = [1]
        else:
            self.pre.append(self.pre[-1] * num)

    def getProduct(self, k: int) -> int:
        if k >= len(self.pre):
            return 0
        return self.pre[-1] // self.pre[-1 - k]


if __name__ == "__main__":
    p = ProductOfNumbers()
    p.add(3)
    p.add(0)
    p.add(2)
    p.add(5)
    p.add(4)
    print(p.getProduct(2))  # 20
    print(p.getProduct(3))  # 40
    print(p.getProduct(4))  # 0
    p.add(8)
    print(p.getProduct(2))  # 32
    # edge cases: only zeros, then a number
    q = ProductOfNumbers()
    q.add(0)
    q.add(0)
    q.add(7)
    print(q.getProduct(1))  # 7
    print(q.getProduct(2))  # 0
    # no zero at all
    r = ProductOfNumbers()
    r.add(2)
    r.add(3)
    r.add(4)
    print(r.getProduct(3))  # 24
    print(r.getProduct(1))  # 4
