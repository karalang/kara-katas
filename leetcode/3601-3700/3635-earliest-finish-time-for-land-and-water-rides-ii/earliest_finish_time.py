#!/usr/bin/env python3
# LeetCode #3635: Earliest Finish Time
# for Land and Water Rides II -- the star
# arm mirrored in Python. Exactly one
# land ride and one water ride, in
# either order; return the earliest
# possible finish time.
#
# For a fixed order only the earliest
# finish of the first category matters,
# since the second ride starts at
# max(first finish, its opening) and
# finishing the first ride later never
# helps. earliest_after scans for that
# minimum end, then prices every second
# ride against it; the answer is the
# smaller of land-first and water-first.
# An empty category is outside the
# constraints and answers 0. Output is
# byte-identical to
# earliest_finish_time.kara.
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


# ---- test harness
# ------------------------ The first two
# cases are the examples in the README:
# land [2, 8] / [4, 1] against water [6]
# / [3] answering 9, and land [5] / [3]
# against water [1] / [10] answering 14.
# Then extras: a single ride each
# opening at 1; a long land ride against
# a short late water ride, and waiting
# for a late land ride after an early
# water ride; the earliest land finish
# coming from the later-opening ride;
# exact duplicates; a dominated late
# ride in each category; a late-opening
# short second ride beating an early
# long one, in both orders; the
# constraint ceiling in one ride each;
# the ceiling rides beside trivial ones;
# a case where water first wins by one;
# both rides opening at 5; the earliest
# finish not being the earliest start,
# nor the shortest duration; a near tie
# between the orders; three land rides
# with the middle one short; and the two
# empty categories, outside the
# constraints, answering 0. Answers are
# printed space-separated on the first
# line: 9 14 3 12 11 5 8 3 7 7 300000 3
# 10 7 7 8 7 6 0 0. Then a big case
# folding the 125 constructed cases
# with x, y and z each in 0..4 (land starts [1 +
# x, 2 + y], land durations [1 + z, 1 +
# x], water starts [1 + y, 3 + z], water
# durations [1 + x, 2 + z]). And 1000
# random cases from the LCG (seed 3635):
# n and m each uniform in 1..4, then the
# land starts, land durations, water
# starts and water durations in that
# order, each uniform in 1..10. Every
# checksum folds an answer as check =
# (check * 131 + got) % 1000000007.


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
    n = 1 + rng.next() % 4
    m = 1 + rng.next() % 4
    land_start = []
    for _i in range(n):
        land_start.append(1 + rng.next() % 10)
    land_duration = []
    for _i in range(n):
        land_duration.append(1 + rng.next() % 10)
    water_start = []
    for _i in range(m):
        water_start.append(1 + rng.next() % 10)
    water_duration = []
    for _i in range(m):
        water_duration.append(1 + rng.next() % 10)
    return (land_start, land_duration,
            water_start, water_duration)


def constructed_case(x, y, z):
    return ([1 + x, 2 + y], [1 + z, 1 + x],
            [1 + y, 3 + z], [1 + x, 2 + z])


def main():
    cases = [
        ([2, 8], [4, 1], [6], [3]),
        ([5], [3], [1], [10]),
        ([1], [1], [1], [1]),
        ([1], [10], [2], [1]),
        ([10], [1], [1], [1]),
        ([3, 1], [1, 10], [2], [2]),
        ([2, 2], [3, 3], [2, 2], [3, 3]),
        ([1, 100], [1, 1], [1, 100], [1, 1]),
        ([1], [5], [6, 1], [1, 10]),
        ([6, 1], [1, 10], [1], [5]),
        ([100000], [100000], [100000], [100000]),
        ([100000, 1], [100000, 1],
         [100000, 1], [100000, 1]),
        ([1, 9], [8, 1], [2, 8], [7, 2]),
        ([5], [1], [5], [1]),
        ([1, 4], [10, 1], [6], [1]),
        ([8, 1], [1, 5], [7], [1]),
        ([2], [3], [3], [2]),
        ([4, 4, 4], [4, 1, 4],
         [4, 4], [1, 4]),
        ([], [], [1], [1]),
        ([1], [1], [], []),
    ]
    print(" ".join(
        str(earliest_finish_time(*c))
        for c in cases))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                big = fold(big, earliest_finish_time(
                    *constructed_case(x, y, z)))
    print(f"big case: checksum {big}")
    rng = Lcg(3635)
    check = 0
    for _case in range(1000):
        check = fold(check, earliest_finish_time(
            *random_case(rng)))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
