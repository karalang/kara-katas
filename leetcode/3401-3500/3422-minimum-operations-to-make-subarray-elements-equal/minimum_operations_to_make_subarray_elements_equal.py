#!/usr/bin/env python3
# LeetCode #3422: Minimum Operations to Make
# Subarray Elements Equal -- Python mirror of the
# star arm: a sliding window split into two ordered
# multisets, `lo` (the lower half, median included)
# and `hi` (the upper half), each with its sum kept
# alongside. Python has no ordered map, so each
# multiset is a sorted list maintained with bisect;
# the median is lo's last element and the cost reads
# off the sums: median * len(lo) - lo_sum + hi_sum -
# median * len(hi). Rebalancing keeps lo at
# (size + 1) // 2 elements.
from bisect import bisect_left, insort


class Window:
    def __init__(self):
        self.lo = []
        self.hi = []
        self.lo_sum = 0
        self.hi_sum = 0

    def median(self):
        return self.lo[-1] if self.lo else 0

    def rebalance(self):
        target = (len(self.lo) + len(self.hi) + 1) // 2
        while len(self.lo) > target:
            v = self.lo.pop()
            insort(self.hi, v)
            self.lo_sum -= v
            self.hi_sum += v
        while len(self.lo) < target and self.hi:
            v = self.hi.pop(0)
            insort(self.lo, v)
            self.hi_sum -= v
            self.lo_sum += v

    def add(self, x):
        if not self.lo or x <= self.median():
            insort(self.lo, x)
            self.lo_sum += x
        else:
            insort(self.hi, x)
            self.hi_sum += x
        self.rebalance()

    def remove(self, x):
        if x <= self.median():
            del self.lo[bisect_left(self.lo, x)]
            self.lo_sum -= x
        else:
            del self.hi[bisect_left(self.hi, x)]
            self.hi_sum -= x
        self.rebalance()

    def cost(self):
        med = self.median()
        return (
            med * len(self.lo)
            - self.lo_sum
            + self.hi_sum
            - med * len(self.hi)
        )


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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    f = minimum_operations_to_make_subarray_elements_equal
    shown = [
        f([4, -3, 2, 1, -4, 6], 3),
        f([-2, -2, 3, 1, 4], 2),
        f([5], 1),
        f([5, 5, 5], 3),
        f([1, 100], 2),
        f([1, 2, 3, 4], 4),
        f([1, 2, 3, 4], 2),
        f([10, 0, 10, 0], 3),
        f([-5, -1, -3], 3),
        f([2, 2, 9, 2], 3),
        f([1000000, -1000000], 2),
        f([3, 1, 2], 3),
        f([8, 8, 1, 8], 2),
        f([4, -3, 2, 1, -4, 6], 5),
        f([4, -3, 2, 1, -4, 6], 6),
        f([-10, 10, -10, 10, -10], 4),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: 1000 values v = ((37i) % 2001) -
    # 1000, k = 500.
    big = [(37 * i) % 2001 - 1000 for i in range(1000)]
    print(f"big case: {f(big, 500)}")
    # 2000 random cases: n in 1..12, values in
    # -10..10, k in 1..n.
    seed = 3422
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(r % 21 - 10)
        seed, r = next_random(seed)
        k = 1 + r % n
        check = fold_check(check, f(nums, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
