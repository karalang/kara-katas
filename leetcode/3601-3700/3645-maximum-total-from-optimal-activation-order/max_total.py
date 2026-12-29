#!/usr/bin/env python3
# LeetCode #3645: Maximum Total from Optimal
# Activation Order -- the star arm mirrored
# in Python. value and limit have length n.
# An inactive element i may be activated
# only while the active count is below
# limit[i]; activating it adds value[i], and
# once the active count becomes x every
# element with limit <= x is permanently
# inactive, even one that was active.
#
# Group by limit: from the group with limit
# L exactly the top L values can be taken
# (at most L of the group can ever fire, and
# the top L of every group do fire by taking
# groups in increasing L, the active count
# returning to 0 after each group), so
# bucket the values by limit, sort each
# bucket descending, and sum its first L
# entries. The empty arrays answer 0, as
# does any element with limit below 1.
# Output is byte-identical to max_total.kara.
#


def max_total(value, limit):
    max_limit = 0
    for i in range(len(value)):
        if limit[i] > max_limit:
            max_limit = limit[i]
    buckets = [[] for _ in range(max_limit + 1)]
    for i in range(len(value)):
        if limit[i] >= 1:
            buckets[limit[i]].append(value[i])
    ans = 0
    for l in range(1, max_limit + 1):
        buckets[l].sort(reverse=True)
        take = min(l, len(buckets[l]))
        for i in range(take):
            ans += buckets[l][i]
    return ans


# ---- test harness
# The first three cases are the examples in
# the README: [3, 5, 8] / [2, 1, 3] answering
# 16, [4, 2, 6] / [1, 1, 1] answering 6, and
# [4, 1, 5, 2] / [3, 3, 2, 3] answering 12.
# Then a singleton; three values at limit 1,
# 2 and 3; a large limit-1 value beside a
# limit-2 group; one limit-2 group where
# only the top two fire; four equal values
# at limit 2; the constraint extreme 100000
# at limit 1 beside a limit-3 singleton;
# distinct limits 4, 3, 2, 1; five values at
# limit 2; a limit-3 group beside a limit-1
# group; a limit-2 group around a limit-1
# value; limits 1, 2, 3 in a row; two
# limit-1 and two limit-2 values; a
# singleton 1; two copies of 100000 at limit
# 2; and the empty arrays, answering 0.
# Answers are printed space-separated on the
# first line: 16 6 12 5 5 9 12 12 103 14
# 100001 14 17 12 17 18 20 1 200000 0. Then
# a big case folding the 125 constructed
# cases with x, y and z each in 0..4 (value
# = [x + 1, y + 1, z + 1, x + y + z + 1],
# limit = [1 + x % 3, 1 + y % 3, 1 + z % 3,
# 1 + (x + 2y + z) % 4]). And 1000 random
# cases from the LCG (seed 3645): kind 0
# draws a length uniform in 1..7, values
# uniform in 1..5 and limits uniform in
# 1..n; kind 1 draws a length uniform in
# 1..6, values uniform in 1..1000 and limits
# uniform in 1..n. Every checksum folds an
# answer as check = (check * 131 + ans) %
# 1000000007.
#


def fold(check, got):
    return (check * 131 + got) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    kind = rng.next() % 2
    value = []
    limit = []
    if kind == 0:
        n = 1 + rng.next() % 7
        for _i in range(n):
            value.append(1 + rng.next() % 5)
            limit.append(1 + rng.next() % n)
    else:
        n = 1 + rng.next() % 6
        for _i in range(n):
            value.append(1 + rng.next() % 1000)
            limit.append(1 + rng.next() % n)
    return value, limit


def constructed_value(x, y, z):
    return [x + 1, y + 1, z + 1, x + y + z + 1]


def constructed_limit(x, y, z):
    return [1 + x % 3, 1 + y % 3, 1 + z % 3,
            1 + (x + 2 * y + z) % 4]


def main():
    cases = [
        ([3, 5, 8], [2, 1, 3]),
        ([4, 2, 6], [1, 1, 1]),
        ([4, 1, 5, 2], [3, 3, 2, 3]),
        ([5], [1]),
        ([5, 4, 3], [1, 1, 1]),
        ([5, 4, 3], [2, 2, 2]),
        ([5, 4, 3], [3, 3, 3]),
        ([10, 1, 1, 1], [1, 2, 2, 2]),
        ([1, 100, 2, 3], [2, 2, 2, 2]),
        ([7, 7, 7, 7], [2, 2, 2, 2]),
        ([100000, 1, 100000], [1, 3, 1]),
        ([2, 3, 4, 5], [4, 3, 2, 1]),
        ([9, 8, 7, 6, 5], [2, 2, 2, 2, 2]),
        ([1, 2, 3, 4, 5, 6], [3, 3, 3, 1, 1, 1]),
        ([8, 8, 1], [2, 1, 2]),
        ([6, 6, 6], [1, 2, 3]),
        ([4, 9, 2, 9], [1, 1, 2, 2]),
        ([1], [1]),
        ([100000, 100000], [2, 2]),
        ([], []),
    ]
    shown = []
    for value, limit in cases:
        shown.append(str(max_total(value, limit)))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                big = fold(big, max_total(
                    constructed_value(x, y, z),
                    constructed_limit(x, y, z)))
    print(f"big case: checksum {big}")
    rng = Lcg(3645)
    check = 0
    for _case in range(1000):
        value, limit = random_case(rng)
        check = fold(check, max_total(value, limit))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
