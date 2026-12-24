#!/usr/bin/env python3
# LeetCode #3464: Maximize the Distance Between Points
# on a Square -- Python mirror of the star arm: map each
# boundary point to its perimeter coordinate, sort, and
# binary-search d in [0, side] (the range where Manhattan
# distance at least d and circular perimeter distance at
# least d coincide for boundary points), deciding
# feasibility by greedy jumps on the doubled sorted array
# from starts within d of the first point.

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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


# The boundary point at perimeter coordinate p, the
# inverse of the mapping in the arms.
def point_at(side, p):
    if p < side:
        return [p, 0]
    if p < 2 * side:
        return [side, p - side]
    if p < 3 * side:
        return [3 * side - p, side]
    return [0, 4 * side - p]


# A random case: side in 3..6, n in 4..12 unique boundary
# points drawn as perimeter coordinates with duplicates
# redrawn, and k in 4..n, as the constraints require.
def random_case(seed):
    seed, r = next_random(seed)
    side = 3 + r % 4
    seed, r = next_random(seed)
    n = 4 + r % 9
    positions = []
    while len(positions) < n:
        seed, r = next_random(seed)
        p = r % (4 * side)
        if p not in positions:
            positions.append(p)
    points = [point_at(side, p) for p in positions]
    seed, r = next_random(seed)
    k = 4 + r % (n - 3)
    return seed, side, points, k


def main():
    shown = [
        max_distance(2, [[0, 2], [2, 0], [2, 2], [0, 0]], 4),
        max_distance(2, [[0, 0], [1, 2], [2, 0], [2, 2], [2, 1]], 4),
        max_distance(2, [[0, 0], [0, 1], [0, 2], [1, 2], [2, 0], [2, 2], [2, 1]], 5),
        max_distance(1, [[0, 0], [0, 1], [1, 0], [1, 1]], 4),
        max_distance(3, [[0, 0], [3, 0], [3, 3], [0, 3]], 4),
        max_distance(4, [[0, 0], [4, 0], [4, 4], [0, 4], [2, 0], [4, 2], [2, 4], [0, 2]], 4),
        max_distance(4, [[0, 0], [4, 0], [4, 4], [0, 4], [2, 0], [4, 2], [2, 4], [0, 2]], 8),
        max_distance(5, [[0, 0], [1, 0], [2, 0], [3, 0], [4, 0], [5, 0]], 4),
        max_distance(10, [[0, 0], [10, 0], [10, 10], [0, 10]], 4),
        max_distance(10, [[0, 0], [10, 0], [10, 10], [0, 10], [5, 0], [10, 5], [5, 10], [0, 5]], 4),
        max_distance(3, [[0, 1], [1, 3], [3, 2], [2, 0]], 4),
        max_distance(1000000000, [[0, 0], [1000000000, 0], [1000000000, 1000000000], [0, 1000000000]], 4),
        max_distance(2, [[0, 0], [2, 0], [2, 2], [0, 2], [1, 0]], 5),
        max_distance(6, [[0, 0], [6, 0], [6, 6], [0, 6], [3, 0], [6, 3], [3, 6], [0, 3]], 8),
        max_distance(4, [[0, 0], [1, 0], [4, 1], [4, 4], [0, 4]], 4),
        max_distance(7, [[0, 0], [7, 2], [5, 7], [0, 5], [2, 0]], 4),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: side = 1000000 with 80 boundary points
    # at perimeter coordinates (i * 39991) % 4000000 --
    # 39991 is coprime to 4000000, so the points are
    # unique -- and k = 4. The count is sized so the brute
    # arm can enumerate its C(80, 4) four-subsets.
    points = [point_at(1000000, (i * 39991) % 4000000)
              for i in range(80)]
    print(f"big case: {max_distance(1000000, points, 4)}")
    # 2000 random cases from the LCG, as random_case above.
    seed = 3464
    check = 0
    for _ in range(2000):
        seed, side, points, k = random_case(seed)
        check = fold_check(check, max_distance(side, points, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
