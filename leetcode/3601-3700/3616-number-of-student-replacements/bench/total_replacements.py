#!/usr/bin/env python3
# Bench for LeetCode #3616: the star
# arm on 50 queries, each an array
# of 100000 ranks generated in the
# loop from the LCG seeded 3616 --
# state = (state * 1103515245 +
# 12345) % 2147483648, draw = state
# / 65536 -- continuing across
# queries, each rank drawn as draw %
# 100000 + 1. Generation is inside
# the timed region for every
# implementation. The sink folds
# every answer as check = (check *
# 131 + ans + 1) % 1000000007 and
# prints "50 cases: checksum N".


def total_replacements(ranks):
    if not ranks:
        return 0
    state = (ranks[0], 0)
    for x in ranks[1:]:
        if x < state[0]:
            state = (x, state[1] + 1)
    return state[1]


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3616)
    check = 0
    for _q in range(50):
        ranks = []
        for _i in range(100000):
            ranks.append(
                rng.next() % 100000 + 1)
        check = (check * 131
                 + total_replacements(ranks)
                 + 1) % 1000000007
    print(f"50 cases: checksum {check}")


if __name__ == "__main__":
    main()
