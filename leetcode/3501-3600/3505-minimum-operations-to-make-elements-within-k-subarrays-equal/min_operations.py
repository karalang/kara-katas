#!/usr/bin/env python3
# LeetCode #3505: Minimum Operations to Make
# Elements Within K Subarrays Equal -- Python
# mirror of the star arm: sliding-median window
# costs plus a two-row DP. Python has no ordered
# map, so the window's lo/hi split (lo the lower
# half with the median, hi the upper half, sizes
# and sums alongside) is two heaps -- lo negated
# -- with lazy deletion: a removal only records
# the value in that side's delayed map, and
# heap tops are
# pruned before they are read.
from heapq import heappop, heappush


class Window:
    def __init__(self):
        self.lo = []  # max-heap by negation
        self.hi = []  # min-heap
        self.delayed_lo = {}
        self.delayed_hi = {}
        self.lo_n = 0
        self.hi_n = 0
        self.lo_sum = 0
        self.hi_sum = 0

    def prune_lo(self):
        while self.lo and self.delayed_lo.get(-self.lo[0], 0) > 0:
            v = -heappop(self.lo)
            self.delayed_lo[v] -= 1

    def prune_hi(self):
        while self.hi and self.delayed_hi.get(self.hi[0], 0) > 0:
            v = heappop(self.hi)
            self.delayed_hi[v] -= 1

    def median(self):
        self.prune_lo()
        return -self.lo[0] if self.lo else 0

    def rebalance(self):
        target = (self.lo_n + self.hi_n + 1) // 2
        while self.lo_n > target:
            v = self.median()
            heappop(self.lo)
            heappush(self.hi, v)
            self.lo_n -= 1
            self.hi_n += 1
            self.lo_sum -= v
            self.hi_sum += v
        while self.lo_n < target and self.hi_n > 0:
            self.prune_hi()
            v = heappop(self.hi)
            heappush(self.lo, -v)
            self.hi_n -= 1
            self.lo_n += 1
            self.hi_sum -= v
            self.lo_sum += v

    def add(self, x):
        if self.lo_n == 0 or x <= self.median():
            heappush(self.lo, -x)
            self.lo_n += 1
            self.lo_sum += x
        else:
            heappush(self.hi, x)
            self.hi_n += 1
            self.hi_sum += x
        self.rebalance()

    def remove(self, x):
        # the side is decided before the lazy mark,
        # by the same rule as the star arm; the
        # sizes and sums move now, the heap entry
        # later
        # the lazy mark goes to the side charged:
        # copies of one value may straddle the
        # split, and a single shared mark could
        # prune a live copy off the other heap
        if x <= self.median():
            self.lo_n -= 1
            self.lo_sum -= x
            self.delayed_lo[x] = self.delayed_lo.get(x, 0) + 1
        else:
            self.hi_n -= 1
            self.hi_sum -= x
            self.delayed_hi[x] = self.delayed_hi.get(x, 0) + 1
        self.rebalance()

    def cost(self):
        med = self.median()
        return med * self.lo_n - self.lo_sum + self.hi_sum - med * self.hi_n


def min_operations(nums, x, k):
    if k <= 0:
        return 0
    n = len(nums)
    w = Window()
    costs = []
    for i, v in enumerate(nums):
        if i >= x:
            w.remove(nums[i - x])
        w.add(v)
        if i + 1 >= x:
            costs.append(w.cost())
    inf = float("inf")
    prev = [0] * (n + 1)
    for _t in range(k):
        cur = [inf] * (n + 1)
        for i in range(1, n + 1):
            cur[i] = cur[i - 1]
            if i >= x and prev[i - x] != inf:
                cand = prev[i - x] + costs[i - x]
                if cand < cur[i]:
                    cur[i] = cand
        prev = cur
    return prev[n]


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    cases = [
        ([5, -2, 1, 3, 7, 3, 6, 4, -1], 3, 2),
        ([9, -2, -2, -2, 1, 5], 2, 2),
        ([5, -2, 1, 3, 7, 3, 6, 4, -1], 3, 1),
        ([1, 1, 1, 1], 2, 2),
        ([1, 100], 2, 1),
        ([1000000, -1000000], 2, 1),
        ([1, 2, 3, 4], 2, 2),
        ([1, 2, 3, 4], 4, 1),
        ([-5, -1, -3], 3, 1),
        ([10, 0, 10, 0, 10, 0], 3, 2),
        ([2, 2, 9, 2, 2, 9], 3, 2),
        ([0, 10, 0, 10], 2, 2),
        ([5, 5, 5, 1, 1, 1], 3, 2),
        ([3, 1, 2, 100, 101, 102], 3, 2),
        ([-1000000, 1000000, -1000000, 1000000], 2, 2),
        ([1, 3, 2, 10, 30, 20], 3, 2),
    ]
    shown = [min_operations(nums, x, k) for nums, x, k in cases]
    print(" ".join(str(v) for v in shown))
    # the big case: 90 values v = ((37i) % 2001) -
    # 1000 cycling through -1000..1000, x = 8,
    # k = 4.
    big = [(37 * i) % 2001 - 1000 for i in range(90)]
    print(f"big case: {min_operations(big, 8, 4)}")
    # 1000 random cases from the LCG (seed 3505):
    # n in 2..=15 drawn first, then values in
    # -10..=10, then x in 2..=n, then k in
    # 1..=n // x.
    seed = 3505
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 2 + r % 14
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(r % 21 - 10)
        seed, r = next_random(seed)
        x = 2 + r % (n - 1)
        seed, r = next_random(seed)
        k = 1 + r % (n // x)
        check = fold_check(check, min_operations(nums, x, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
