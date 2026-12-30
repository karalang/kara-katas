#!/usr/bin/env python3
# Bench for LeetCode #3661: the star arm
# on 48 cases generated in the loop. Each
# case has 10000 robots and 10000 walls.
# Positions are a modular permutation of
# 1..999983 (999983 is prime): robot i
# stands at 1 + (i * 104729 +
# robot_offset) % 999983 and wall j at 1 +
# (j * 99991 + wall_offset) % 999983, the
# offsets drawn from the LCG seeded 3661
# -- state = (state * 1103515245 + 12345)
# % 2147483648, draw = state / 65536 --
# continuing across cases, so both arrays
# arrive unsorted and the sorts are real
# work. Each distance is 1 + draw % 250,
# drawn between the two offsets; sorted
# neighbours stand about 100 apart, so a
# bullet reaches across roughly two gaps
# and the direction choices genuinely
# trade off. Answers run from 8957 to 9117
# of the 10000 walls. The work is the two
# sorts, then the forward program's
# binary-search interval counts, on top of
# the same generation loop every
# implementation runs. Generation is
# inside the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + ans) %
# 1000000007 and prints "48 cases:
# checksum N".

from bisect import bisect_left, bisect_right


def max_walls(robots, distance, walls):
    if (len(robots) != len(distance)
            or not robots or not walls):
        return 0
    pairs = sorted(zip(
        robots, [max(d, 0) for d in distance]))
    ws = sorted(walls)

    def count(lo, hi):
        if lo > hi:
            return 0
        return (bisect_right(ws, hi)
                - bisect_left(ws, lo))

    n = len(pairs)
    pos, dist = pairs[0]
    right_hi = pos + dist
    if n > 1:
        right_hi = min(right_hi, pairs[1][0] - 1)
    dp_left = count(pos - dist, pos)
    dp_right = count(pos, right_hi)
    for i in range(1, n):
        pos, dist = pairs[i]
        prev_pos, prev_dist = pairs[i - 1]
        left_lo = max(pos - dist, prev_pos + 1)
        gain_from_left = count(left_lo, pos)
        prev_end = min(prev_pos + prev_dist,
                       pos - 1)
        gain_from_right = count(
            max(left_lo, prev_end + 1), pos)
        new_left = max(dp_left + gain_from_left,
                       dp_right + gain_from_right)
        right_hi = pos + dist
        if i + 1 < n:
            right_hi = min(right_hi,
                           pairs[i + 1][0] - 1)
        new_right = (max(dp_left, dp_right)
                     + count(pos, right_hi))
        dp_left, dp_right = new_left, new_right
    return max(dp_left, dp_right)


def main():
    state = 3661
    check = 0
    for _case in range(48):
        state = (state * 1103515245
                 + 12345) % 2147483648
        robot_offset = (state // 65536) % 999983
        robots = []
        distance = []
        for i in range(10000):
            robots.append(
                1 + (i * 104729 + robot_offset)
                % 999983)
            state = (state * 1103515245
                     + 12345) % 2147483648
            distance.append(
                1 + (state // 65536) % 250)
        state = (state * 1103515245
                 + 12345) % 2147483648
        wall_offset = (state // 65536) % 999983
        walls = [1 + (j * 99991 + wall_offset)
                 % 999983 for j in range(10000)]
        ans = max_walls(robots, distance, walls)
        check = (check * 131 + ans) % 1000000007
    print(f"48 cases: checksum {check}")


if __name__ == "__main__":
    main()
