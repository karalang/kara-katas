#!/usr/bin/env python3
# Bench for LeetCode #3625: the
# star arm on 20 queries, each
# the 25x20 grid of 500 points
# (the constraint ceiling),
# point (j, i) for j in 0..25
# and i in 0..20, regenerated
# inside the loop. Generation
# is inside the timed region for
# every implementation. Each
# query answers 63639398. The
# sink folds every answer as
# check = (check * 131 + got) %
# 1000000007 and prints "20
# cases: checksum N".

import math


def choose2(c):
    return c * (c - 1) // 2


def trapezoids_ii(points):
    for p in points:
        if len(p) != 2:
            return 0
    by_dir = {}
    by_line = {}
    by_mid = {}
    by_mid_dir = {}
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            x1, y1 = points[i]
            x2, y2 = points[j]
            dx = x2 - x1
            dy = y2 - y1
            if dx == 0 and dy == 0:
                return 0
            g = math.gcd(dx, dy)
            dx //= g
            dy //= g
            if dx < 0 or (dx == 0 and dy < 0):
                dx = -dx
                dy = -dy
            c = dy * x1 - dx * y1
            dir_key = (dx + 2000) * 4001 \
                + (dy + 2000)
            line_key = dir_key * 8000001 \
                + (c + 4000000)
            mid_key = (x1 + x2 + 2000) * 4001 \
                + (y1 + y2 + 2000)
            mid_dir_key = mid_key * 16008001 \
                + dir_key
            by_dir[dir_key] = \
                by_dir.get(dir_key, 0) + 1
            by_line[line_key] = \
                by_line.get(line_key, 0) + 1
            by_mid[mid_key] = \
                by_mid.get(mid_key, 0) + 1
            by_mid_dir[mid_dir_key] = \
                by_mid_dir.get(mid_dir_key, 0) + 1
    ans = 0
    for c in by_dir.values():
        ans += choose2(c)
    for c in by_line.values():
        ans -= choose2(c)
    for c in by_mid.values():
        ans -= choose2(c)
    for c in by_mid_dir.values():
        ans += choose2(c)
    return ans


def main():
    check = 0
    for _q in range(20):
        points = [[j, i]
                  for i in range(20)
                  for j in range(25)]
        check = (check * 131
                 + trapezoids_ii(points)) \
            % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
