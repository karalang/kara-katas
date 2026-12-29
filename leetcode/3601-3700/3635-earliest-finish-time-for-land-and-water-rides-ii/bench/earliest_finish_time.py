#!/usr/bin/env python3
# Bench for LeetCode #3635: the star arm
# on 50 queries, each at the constraint
# ceiling of n = m = 50000 rides,
# generated in the loop from the LCG
# seeded 3635 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw
# = state / 65536 -- continuing across
# queries. Each query draws the 50000
# land starts, 50000 land durations,
# 50000 water starts and 50000 water
# durations in that order, each value 1
# + draw % 100000, so starts and
# durations spread over the whole
# 1..100000 constraint range.
# Generation is inside the timed region
# for every implementation. The sink
# folds every answer as check = (check *
# 131 + got) % 1000000007 and prints
# "50 cases: checksum N".
#


def earliest_after(first_start, first_duration,
                   second_start, second_duration):
    first_end = first_start[0] + first_duration[0]
    for i in range(1, len(first_start)):
        end = first_start[i] + first_duration[i]
        if end < first_end:
            first_end = end
    best = None
    for j in range(len(second_start)):
        start = second_start[j]
        if first_end > start:
            start = first_end
        cand = start + second_duration[j]
        if best is None or cand < best:
            best = cand
    return best


def earliest_finish_time(land_start, land_duration,
                         water_start, water_duration):
    if len(land_start) == 0 or len(water_start) == 0:
        return 0
    land_first = earliest_after(
        land_start, land_duration,
        water_start, water_duration)
    water_first = earliest_after(
        water_start, water_duration,
        land_start, land_duration)
    if land_first < water_first:
        return land_first
    return water_first



class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3635)
    check = 0
    for _q in range(50):
        land_start = []
        for _i in range(50000):
            land_start.append(
                1 + rng.next() % 100000)
        land_duration = []
        for _i in range(50000):
            land_duration.append(
                1 + rng.next() % 100000)
        water_start = []
        for _i in range(50000):
            water_start.append(
                1 + rng.next() % 100000)
        water_duration = []
        for _i in range(50000):
            water_duration.append(
                1 + rng.next() % 100000)
        check = (check * 131
                 + earliest_finish_time(
                     land_start, land_duration,
                     water_start, water_duration)
                 ) % 1000000007
    print(f"50 cases: checksum {check}")


if __name__ == "__main__":
    main()
