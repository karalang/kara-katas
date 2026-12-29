#!/usr/bin/env python3
# LeetCode #3624: Number of Integers
# With Popcount-Depth Equal to K II --
# the star arm mirrored in Python. Depth
# iterates popcount until reaching 1,
# depth(1) = 0; a query [1, l, r, k]
# counts elements of nums[l..r] with
# depth exactly k and [2, idx, val] sets
# nums[idx] = val. One Fenwick tree per
# depth 0..5 over the positions, in one
# flat list, built in linear time; a
# range count is prefix(r) - prefix(l -
# 1) and an update moves one unit
# between trees when the depth changes.
# Malformed rows, bad ranges,
# out-of-range updates and values <= 0
# (depth -1) are handled as in the Kara
# arm. Output is byte-identical to
# popcount_depth_ii.kara.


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


# ---- test harness
# ------------------------ The first
# three cases are the examples, then the
# same extras as the Kara harness: a
# single 1 at every k; a single 127
# updated to 1; no elements; no queries;
# only updates; one element of each
# depth 0..4 at every k plus a subrange;
# no-op and repeated updates; boundary
# indices; values at the 10^15 ceiling
# and 2^49; malformed rows; depth-4
# values at k = 5; and powers of two.
# Then the ten constructed big
# configurations and 1000 random cases
# from the LCG (seed 3624), generated
# exactly as in the Kara harness,
# folding every answer as check = (check
# * 131 + got) % 1000000007.


POOL = [1, 2, 3, 4, 7, 15, 31, 127,
        255, 1024, 1000000000000000,
        562949953421312]


def fold(check, got):
    return (check * 131 + got) % 1000000007


def fold_answers(check, answers):
    for a in answers:
        check = fold(check, a)
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 10 * t
    nums = [POOL[(i * t) % 12]
            for i in range(n)]
    queries = []
    for j in range(20 * t):
        if j % 3 == 2:
            queries.append(
                [2, (j * 7) % n,
                 POOL[(j + t) % 12]])
        else:
            l = (j * 3) % n
            r = (j * 5 + t) % n
            if l > r:
                l, r = r, l
            queries.append(
                [1, l, r, (j + t) % 6])
    return nums, queries


def random_case(rng):
    n = 1 + rng.next() % 12
    nums = [POOL[rng.next() % 12]
            for _ in range(n)]
    q = 1 + rng.next() % 24
    queries = []
    for _ in range(q):
        if rng.next() % 3 == 2:
            queries.append(
                [2, rng.next() % n,
                 POOL[rng.next() % 12]])
        else:
            l = rng.next() % n
            r = rng.next() % n
            if l > r:
                l, r = r, l
            queries.append(
                [1, l, r, rng.next() % 6])
    return nums, queries


def main():
    case_nums = [
        [2, 4],
        [3, 5, 6],
        [1, 2],
        [1],
        [127],
        [],
        [2, 3, 7],
        [2, 3],
        [1, 2, 3, 7, 127],
        [2, 2, 2],
        [3, 1, 3, 1, 3],
        [1000000000000000,
         562949953421312,
         999999999999999],
        [2, 3],
        [127, 2047, 8191],
        [1, 2, 4, 8, 16, 1024],
    ]
    case_queries = [
        [[1, 0, 1, 1], [2, 1, 1],
         [1, 0, 1, 0]],
        [[1, 0, 2, 2], [2, 1, 4],
         [1, 1, 2, 1], [1, 0, 1, 0]],
        [[1, 0, 1, 1], [2, 0, 3],
         [1, 0, 0, 1], [1, 0, 0, 2]],
        [[1, 0, 0, 0], [1, 0, 0, 1],
         [1, 0, 0, 2], [1, 0, 0, 3],
         [1, 0, 0, 4], [1, 0, 0, 5]],
        [[1, 0, 0, 3], [1, 0, 0, 4],
         [1, 0, 0, 5], [2, 0, 1],
         [1, 0, 0, 0], [1, 0, 0, 4]],
        [[1, 0, 0, 0], [2, 0, 5]],
        [],
        [[2, 0, 7], [2, 1, 1]],
        [[1, 0, 4, 0], [1, 0, 4, 1],
         [1, 0, 4, 2], [1, 0, 4, 3],
         [1, 0, 4, 4], [1, 0, 4, 5],
         [1, 1, 3, 2], [1, 1, 3, 3]],
        [[1, 0, 2, 1], [2, 1, 2],
         [1, 0, 2, 1], [2, 1, 3],
         [1, 0, 2, 1], [1, 0, 2, 2],
         [2, 1, 1], [1, 0, 2, 0]],
        [[1, 0, 0, 2], [1, 4, 4, 2],
         [1, 0, 4, 0], [1, 2, 2, 2],
         [2, 0, 1], [2, 4, 1],
         [1, 0, 4, 0], [1, 0, 4, 2]],
        [[1, 0, 2, 3], [1, 0, 2, 1],
         [1, 0, 2, 4], [2, 1, 127],
         [1, 0, 2, 4], [1, 0, 2, 1]],
        [[1, 0, 1], [3, 0, 1, 1], [2, 0],
         [1, 0, 1, 9], [1, 1, 0, 1],
         [2, 5, 7], [1, 0, 1, 1],
         [1, 0, 1, 2]],
        [[1, 0, 2, 5], [1, 0, 2, 4],
         [2, 1, 255], [1, 0, 2, 4],
         [1, 0, 2, 2]],
        [[1, 0, 5, 0], [1, 0, 5, 1],
         [1, 0, 5, 2]],
    ]
    shown = []
    for nums, queries in zip(case_nums,
                             case_queries):
        answers = popcount_depth_ii(
            nums, queries)
        shown.append(
            ",".join(str(a) for a in answers)
            if answers else "-")
    print(" ".join(shown))
    big = 0
    for t in range(1, 11):
        nums, queries = big_case(t)
        big = fold_answers(
            big, popcount_depth_ii(
                nums, queries))
    print(f"big case: checksum {big}")
    rng = Lcg(3624)
    check = 0
    for _ in range(1000):
        nums, queries = random_case(rng)
        check = fold_answers(
            check, popcount_depth_ii(
                nums, queries))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
