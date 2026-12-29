#!/usr/bin/env python3
# Bench for LeetCode #3645: the star arm on
# 20 queries, each at the constraint ceiling
# of n = 100000, generated in the loop from
# the LCG seeded 3645 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw =
# state / 65536 -- continuing across queries.
# Each element draws a value uniform in
# 1..100000 and then a limit uniform in
# 1..100, inside the constraint range, so
# each of the 100 limit groups holds about
# 1000 values and sorting every bucket
# descending to take its top L does real
# work on every query. Generation is inside
# the timed region for every implementation.
# The sink folds every answer as check =
# (check * 131 + ans) % 1000000007 and prints
# "20 cases: checksum N".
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


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3645)
    check = 0
    for _q in range(20):
        value = []
        limit = []
        for _i in range(100000):
            value.append(1 + rng.next() % 100000)
            limit.append(1 + rng.next() % 100)
        got = max_total(value, limit)
        check = (check * 131 + got) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
