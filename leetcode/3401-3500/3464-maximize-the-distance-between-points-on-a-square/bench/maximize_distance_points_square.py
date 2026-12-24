#!/usr/bin/env python3
# LeetCode #3464 bench -- Python: the star arm (perimeter
# coordinates, binary search on d, greedy circular jumps
# on the doubled array) on 50 random cases of 15000
# boundary points on a side-1000000000 square at k = 25,
# points drawn as perimeter coordinates from the LCG
# (three draws combined per coordinate). The checksum
# folds in each answer.

from bisect import bisect_left


def max_distance(side, points, k):
    coords = []
    for x, y in points:
        if y == 0:
            coords.append(x)
        elif x == side:
            coords.append(side + y)
        elif y == side:
            coords.append(3 * side - x)
        else:
            coords.append(4 * side - y)
    coords.sort()
    n = len(coords)
    doubled = [coords[i % n] + (0 if i < n else 4 * side)
               for i in range(2 * n)]

    def feasible(d):
        if d <= 0:
            return True
        start = 0
        while start == 0 or (start < n and coords[start] - coords[0] < d):
            cur = start
            ok = True
            for _ in range(k - 1):
                cur = bisect_left(doubled, doubled[cur] + d,
                                  cur + 1, start + n)
                if cur >= start + n:
                    ok = False
                    break
            if ok and doubled[cur] + d <= doubled[start] + 4 * side:
                return True
            start += 1
        return False

    lo = 0
    hi = min(side, 4 * side // k) + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if feasible(mid):
            lo = mid
        else:
            hi = mid
    return lo


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def point_at(side, p):
    if p < side:
        return [p, 0]
    if p < 2 * side:
        return [side, p - side]
    if p < 3 * side:
        return [3 * side - p, side]
    return [0, 4 * side - p]


def main():
    seed = 3464
    check = 0
    for _case in range(50):
        points = []
        for _i in range(15000):
            seed, a = next_random(seed)
            seed, b = next_random(seed)
            seed, c = next_random(seed)
            p = ((a * 32768 + b) * 32768 + c) % 4000000000
            points.append(point_at(1000000000, p))
        check = (check * 131 + max_distance(1000000000, points, 25)) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
