#!/usr/bin/env python3
# LeetCode #3661: Maximum Walls Destroyed
# by Robots -- Python mirror of the star
# arm. Sorting the robots by position, a
# wall between two neighbours can only be
# reached by those two, so a forward
# dynamic program whose state is the
# previous robot's direction suffices: a
# right shot is clipped at the next robot,
# and a left shot is clipped past the
# previous robot's right reach when that
# robot fired right, so no gap wall is
# counted twice. Interval counts are
# binary searches over the sorted walls.
# Empty robots or walls, and a mismatched
# distance array, answer 0; a negative
# distance behaves as 0. The output is
# byte-identical to the Kara arms.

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


def fold(check, ans):
    return (check * 131 + ans) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    robots = [2 + 4 * i + (t + i) % 3
              for i in range(6)]
    distance = [1 + (t + 2 * i) % 7
                for i in range(6)]
    walls = [1 + (j * 5 + t) % 29
             for j in range(14)]
    return robots, distance, walls


def random_case(rng):
    n = 1 + rng.next() % 8
    robots = []
    while len(robots) < n:
        p = 1 + rng.next() % 16
        if p not in robots:
            robots.append(p)
    distance = [1 + rng.next() % 6
                for _ in range(n)]
    m = 1 + rng.next() % 12
    walls = []
    while len(walls) < m:
        p = 1 + rng.next() % 16
        if p not in walls:
            walls.append(p)
    return robots, distance, walls


def main():
    cases = [
        ([4], [3],
         [1, 10]),
        ([10, 2], [5, 1],
         [5, 2, 7]),
        ([1, 2], [100, 1],
         [10]),
        ([5], [1],
         [5]),
        ([5], [3],
         [2, 3, 9]),
        ([5], [3],
         [1, 6, 7, 8]),
        ([5], [2],
         [1, 9]),
        ([5], [2],
         [3, 5, 7]),
        ([3, 7], [3, 3],
         [4, 5, 6]),
        ([1, 5], [10, 1],
         [5]),
        ([1, 5], [10, 1],
         [6]),
        ([1, 5], [10, 1],
         [7]),
        ([2, 8], [5, 5],
         [4, 5, 6]),
        ([5, 11], [4, 4],
         [1, 2, 8, 14, 15]),
        ([5, 11], [4, 4],
         [1, 7, 8, 9, 14]),
        ([3, 4], [10, 10],
         [1, 2, 3, 4, 5, 6]),
        ([11, 5], [4, 4],
         [14, 1, 8, 2, 15]),
        ([5, 11], [6, 6],
         [5, 11]),
        ([2, 5, 8, 11], [2, 2, 2, 2],
         [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
          11, 12]),
        ([3, 6, 9], [1, 1, 1],
         [3, 6, 9, 4, 8]),
        ([1000000000], [100000],
         [999900000, 1000000000]),
        ([10, 20, 30], [9, 9, 9],
         [1, 11, 19, 21, 29, 39]),
        ([10, 20, 30], [5, 15, 5],
         [6, 14, 16, 24, 26, 34]),
        ([6, 12, 18, 24], [5, 5, 5, 5],
         [1, 7, 11, 13, 17, 19, 23, 29]),
        ([17, 59, 32, 11, 72, 18], [5, 7, 6, 5, 2, 10],
         [17, 25, 33, 29, 54, 53, 18, 35,
          39, 37, 20, 14, 34, 13, 16, 58,
          22, 51, 56, 27, 10, 15, 12, 23,
          45, 43, 21, 2, 42, 7, 32, 40,
          8, 9, 1, 5, 55, 30, 38, 4, 3,
          31, 36, 41, 57, 28, 11, 49, 26,
          19, 50, 52, 6, 47, 46, 44, 24,
          48]),
        ([8], [0],
         [8, 7, 9]),
    ]
    print(" ".join(
        str(max_walls(r, d, w))
        for r, d, w in cases))
    big = 0
    for t in range(200):
        r, d, w = big_case(t)
        big = fold(big, max_walls(r, d, w))
    print(f"big case: checksum {big}")
    rng = Lcg(3661)
    check = 0
    for _ in range(1000):
        r, d, w = random_case(rng)
        check = fold(check, max_walls(r, d, w))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
