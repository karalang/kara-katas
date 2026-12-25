#!/usr/bin/env python3
# LeetCode #3588: Find Maximum Area of a
# Triangle -- Python mirror of the star arm:
# group points by x and by y, keeping each
# group's (min, max) of the other coordinate,
# and score every group as span times the
# distance to the farther global extreme on
# its axis. Twice the area is that product;
# -1 when nothing scores above zero. The
# output is byte-identical to the Kara arms.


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


def fold_check(check, got):
    return (check * 131 + (got + 1) % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 3 + rng.next() % 8
    pts = []
    while len(pts) < n:
        p = [1 + rng.next() % 6, 1 + rng.next() % 6]
        if p not in pts:
            pts.append(p)
    return pts


def main():
    cases = [
        [[1, 1], [1, 2], [3, 2], [3, 3]],
        [[1, 1], [2, 2], [3, 3]],
        [[1, 1], [1, 4], [5, 1]],
        [[1, 1], [6, 1], [3, 4]],
        [[2, 1], [2, 5], [2, 9]],
        [[1, 2], [5, 2], [9, 2]],
        [[1, 1], [2, 3], [4, 4]],
        [[1, 1], [1, 3], [2, 1]],
        [[1, 1], [1, 3], [3, 1], [3, 3]],
        [[1, 1], [1, 2], [11, 1], [11, 2]],
        [[1, 1], [1, 11], [2, 6], [4, 6]],
        [[1, 1], [3, 1], [3, 4], [6, 2]],
        [[1, 1], [1, 1000000], [1000000, 1]],
        [[1, 1], [2, 1], [2, 1000000]],
        [[1, 2], [3, 2], [2, 5], [2, 6]],
        [[5, 1], [5, 2], [5, 9], [1, 5]],
        [[1, 1], [1, 5], [4, 1], [4, 5], [2, 3]],
        [[1, 1], [1, 11], [10, 1], [10, 2],
         [6, 6]],
        [[1, 1], [1, 2]],
    ]
    shown = [max_triangle_area(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    grid = [[gx, gy] for gy in range(1, 4)
            for gx in range(1, 4)]
    big = 0
    for mask in range(512):
        pts = [grid[b] for b in range(9)
               if mask >> b & 1]
        big = fold_check(big, max_triangle_area(pts))
    print(f"big case: checksum {big}")
    rng = Lcg(3588)
    check = 0
    for _ in range(1000):
        check = fold_check(
            check, max_triangle_area(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
