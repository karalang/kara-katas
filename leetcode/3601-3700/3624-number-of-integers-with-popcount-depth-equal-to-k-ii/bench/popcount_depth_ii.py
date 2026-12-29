#!/usr/bin/env python3
# Bench for LeetCode #3624: the star arm
# on 3 cases, each with n = 100000
# elements and q = 100000 queries (both
# constraint ceilings) generated in the
# loop from the LCG seeded 3624 -- state
# = (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536 --
# continuing across cases. Each element
# is pool[draw % 12] for the
# twelve-value pool of depths 0..4 used
# in the harness. Each query draws kind
# = draw % 3: kind 2 is an update [2,
# draw % n, pool[draw % 12]]; otherwise
# a range count [1, l, r, draw % 6] with
# l and r two draws modulo n, swapped
# into order. Generation is inside the
# timed region for every implementation.
# The sink folds every answer as check =
# (check * 131 + got) % 1000000007 and
# prints "3 cases: checksum 242435102".


POOL = [1, 2, 3, 4, 7, 15, 31, 127,
        255, 1024, 1000000000000000,
        562949953421312]


def depth_of(x):
    if x <= 0:
        return -1
    d = 0
    while x != 1:
        x = x.bit_count()
        d += 1
    return d


def popcount_depth_ii(nums, queries):
    n = len(nums)
    stride = n + 2
    depths = [depth_of(x) for x in nums]
    bit = [0] * (6 * stride)
    for i, d in enumerate(depths):
        if 0 <= d <= 5:
            bit[d * stride + i + 1] += 1
    for i in range(1, n + 1):
        j = i + (i & -i)
        if j <= n:
            for k in range(6):
                bit[k * stride + j] += \
                    bit[k * stride + i]

    def bit_add(k, idx, delta):
        i = idx + 1
        while i <= n:
            bit[k * stride + i] += delta
            i += i & -i

    def bit_prefix(k, idx):
        if idx < 0:
            return 0
        total = 0
        i = idx + 1
        while i > 0:
            total += bit[k * stride + i]
            i -= i & -i
        return total

    answers = []
    for q in queries:
        if len(q) >= 1 and q[0] == 1:
            if len(q) != 4:
                continue
            _, l, r, k = q
            if k < 0 or k > 5 or l < 0 \
                    or r >= n or l > r:
                answers.append(0)
            else:
                answers.append(
                    bit_prefix(k, r)
                    - bit_prefix(k, l - 1))
        elif len(q) >= 1 and q[0] == 2:
            if len(q) != 3:
                continue
            _, idx, val = q
            if idx < 0 or idx >= n:
                continue
            old = depths[idx]
            new = depth_of(val)
            if old != new:
                if 0 <= old <= 5:
                    bit_add(old, idx, -1)
                if 0 <= new <= 5:
                    bit_add(new, idx, 1)
                depths[idx] = new
    return answers


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3624)
    check = 0
    for _case in range(3):
        nums = [POOL[rng.next() % 12]
                for _ in range(100000)]
        queries = []
        for _ in range(100000):
            if rng.next() % 3 == 2:
                queries.append(
                    [2, rng.next() % 100000,
                     POOL[rng.next() % 12]])
            else:
                l = rng.next() % 100000
                r = rng.next() % 100000
                if l > r:
                    l, r = r, l
                queries.append(
                    [1, l, r, rng.next() % 6])
        for a in popcount_depth_ii(
                nums, queries):
            check = (check * 131 + a) \
                % 1000000007
    print(f"3 cases: checksum {check}")


if __name__ == "__main__":
    main()
