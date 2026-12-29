#!/usr/bin/env python3
# Bench for LeetCode #3638: the star arm
# on 100 queries, each at the constraint
# ceiling of n = 100000, generated in the
# loop from the LCG seeded 3638 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536 --
# continuing across queries. Each parcel
# weight is 1 + draw % 1000000, uniform in
# 1..1000000, inside the 1..1000000000
# constraint range, so shipments close
# every few parcels and the answer per
# query is in the tens of thousands.
# Generation is inside the timed region
# for every implementation. The sink folds
# every answer as check = (check * 131 +
# answer) % 1000000007 and prints "100
# cases: checksum N".
#


def max_balanced_shipments(weight):
    ans = 0
    mx = None
    for x in weight:
        if mx is not None and x < mx:
            ans += 1
            mx = None
        elif mx is None:
            mx = x
        else:
            mx = max(mx, x)
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3638)
    check = 0
    for _q in range(100):
        weight = []
        for _i in range(100000):
            weight.append(1 + rng.next() % 1000000)
        got = max_balanced_shipments(weight)
        check = (check * 131 + got) % 1000000007
    print(f"100 cases: checksum {check}")


if __name__ == "__main__":
    main()
