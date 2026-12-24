#!/usr/bin/env python3
# LeetCode #3505 bench -- Python: the star arm
# (sliding lo/hi window costs plus the two-row
# DP) on 10 arrays from the LCG (seed 3505),
# each 10000 values in -1000000..1000000 (two
# draws combined per value, since one draw only
# reaches 32767), x = 250, k = 15. Python has no
# ordered map, so the two multisets are heaps
# (lo negated) with lazy deletion, each side
# with its own delayed map. The checksum folds
# in each answer. Generation is inside the
# timed region.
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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3505
    check = 0
    for _case in range(10):
        nums = []
        for _i in range(10000):
            seed, hi = next_random(seed)
            seed, lo = next_random(seed)
            nums.append((hi * 32768 + lo) % 2000001 - 1000000)
        got = min_operations(nums, 250, 15)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"10 random cases: checksum {check}")


if __name__ == "__main__":
    main()
