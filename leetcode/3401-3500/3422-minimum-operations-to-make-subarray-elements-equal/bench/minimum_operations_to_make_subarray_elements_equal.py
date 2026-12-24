#!/usr/bin/env python3
# LeetCode #3422 bench -- Python: the star arm's
# window split (lo the lower half with the median,
# hi the upper half, sums kept alongside) on 5
# arrays from the LCG, each 100000 values in
# -1000000..1000000 (two draws combined, since one
# draw only reaches 32767), k = 50000. Python has
# no ordered map, so the two multisets are heaps
# (lo negated) with lazy deletion: a removal only
# records the value in `delayed`, and heap tops are
# pruned before they are read. The checksum folds
# in each answer. Generation is inside the timed
# region.
from heapq import heappop, heappush


class Window:
    def __init__(self):
        self.lo = []  # max-heap by negation
        self.hi = []  # min-heap
        self.delayed = {}
        self.lo_n = 0
        self.hi_n = 0
        self.lo_sum = 0
        self.hi_sum = 0

    def prune_lo(self):
        while self.lo and self.delayed.get(-self.lo[0], 0) > 0:
            v = -heappop(self.lo)
            self.delayed[v] -= 1

    def prune_hi(self):
        while self.hi and self.delayed.get(self.hi[0], 0) > 0:
            v = heappop(self.hi)
            self.delayed[v] -= 1

    def median(self):
        self.prune_lo()
        return -self.lo[0] if self.lo else 0

    def rebalance(self):
        target = (self.lo_n + self.hi_n + 1) // 2
        while self.lo_n > target:
            self.prune_lo()
            v = -heappop(self.lo)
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
        # the side is decided before the lazy mark, by
        # the same rule as the star arm; the sums and
        # sizes move now, the heap entry later
        if x <= self.median():
            self.lo_n -= 1
            self.lo_sum -= x
        else:
            self.hi_n -= 1
            self.hi_sum -= x
        self.delayed[x] = self.delayed.get(x, 0) + 1
        self.rebalance()

    def cost(self):
        med = self.median()
        return med * self.lo_n - self.lo_sum + self.hi_sum - med * self.hi_n


def minimum_operations_to_make_subarray_elements_equal(nums, k):
    if k <= 0 or k > len(nums):
        return 0
    w = Window()
    ans = -1
    for i, x in enumerate(nums):
        if i >= k:
            w.remove(nums[i - k])
        w.add(x)
        if i + 1 >= k:
            c = w.cost()
            if ans < 0 or c < ans:
                ans = c
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3422
    check = 0
    for _q in range(5):
        nums = []
        for _i in range(100000):
            seed, a = next_random(seed)
            seed, b = next_random(seed)
            nums.append((a * 32768 + b) % 2000001 - 1000000)
        got = minimum_operations_to_make_subarray_elements_equal(nums, 50000)
        check = (check * 131 + got) % 1000000007
    print(f"5 queries: checksum {check}")


if __name__ == "__main__":
    main()
