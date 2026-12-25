#!/usr/bin/env python3
# Bench for LeetCode #3588: the star arm on 20
# cases of n = 100000 (the constraint
# ceiling), generated in the loop: for case c
# and index i, idx = (i * 7919 + c * 104729) %
# 1000000 and the point is (idx % 1000 + 1,
# idx / 1000 + 1) -- 7919 is coprime to
# 1000000, so the points in a case are unique,
# spread over a 1000-by-1000 grid with about
# 100 points sharing each x and each y, which
# is what makes the grouping dicts and the
# span-times-height scoring do real work.
# Generation is inside the timed region for
# every implementation. The sink folds every
# answer as check = (check * 131 + (got + 1) %
# 1000000007) % 1000000007 and prints "20
# cases: checksum N".


def max_triangle_area(coords):
    if len(coords) < 3:
        return -1
    by_x = {}
    by_y = {}
    min_x = max_x = coords[0][0]
    min_y = max_y = coords[0][1]
    for x, y in coords:
        min_x = min(min_x, x)
        max_x = max(max_x, x)
        min_y = min(min_y, y)
        max_y = max(max_y, y)
        lo, hi = by_x.get(x, (y, y))
        by_x[x] = (min(lo, y), max(hi, y))
        lo, hi = by_y.get(y, (x, x))
        by_y[y] = (min(lo, x), max(hi, x))
    best = 0
    for x, (lo, hi) in by_x.items():
        cand = (hi - lo) * max(x - min_x, max_x - x)
        best = max(best, cand)
    for y, (lo, hi) in by_y.items():
        cand = (hi - lo) * max(y - min_y, max_y - y)
        best = max(best, cand)
    return best if best > 0 else -1


def main():
    check = 0
    for c in range(20):
        coords = []
        for i in range(100000):
            idx = (i * 7919 + c * 104729) % 1000000
            coords.append([idx % 1000 + 1,
                           idx // 1000 + 1])
        got = max_triangle_area(coords)
        check = (check * 131
                 + (got + 1) % 1000000007) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
