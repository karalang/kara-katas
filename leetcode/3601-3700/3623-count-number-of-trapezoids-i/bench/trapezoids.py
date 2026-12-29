#!/usr/bin/env python3
# Bench for LeetCode #3623: the
# star arm on 20 queries, each
# 100000 points (the constraint
# ceiling) generated in the loop
# from the LCG seeded 3623 --
# state = (state * 1103515245 +
# 12345) % 2147483648, draw =
# state / 65536 -- continuing
# across queries. Point i is
# [i - 50000, draw % 4096 -
# 2048], one draw per point, so
# x keeps points distinct and
# about 24 points share each of
# the 4096 y levels. Generation
# is inside the timed region for
# every implementation. The sink
# folds every answer as check =
# (check * 131 + got) %
# 1000000007 and prints "20
# cases: checksum N".


def trapezoids(points):
    counts = {}
    for p in points:
        if len(p) != 2:
            return 0
        counts[p[1]] = counts.get(p[1], 0) + 1
    ans = 0
    prev = 0
    for c in counts.values():
        pairs = (c * (c - 1) // 2) % 1000000007
        ans = (ans + pairs * prev) % 1000000007
        prev = (prev + pairs) % 1000000007
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3623)
    check = 0
    for _q in range(20):
        points = []
        for i in range(100000):
            r = rng.next()
            points.append([i - 50000,
                           r % 4096 - 2048])
        check = (check * 131
                 + trapezoids(points)) \
            % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
