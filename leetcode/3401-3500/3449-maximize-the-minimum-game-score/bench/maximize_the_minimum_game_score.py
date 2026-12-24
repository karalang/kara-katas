#!/usr/bin/env python3
# LeetCode #3449 bench -- Python: the star arm
# (binary search on the answer, greedy left-to-
# right feasibility sweep) on 6 random cases from
# the LCG: 40000..50000 games, points
# 500000..1000000, m = 10^9. The checksum folds
# in each case's answer. Generation is inside
# the timed region.


def feasible(points, m, x):
    if x <= 0:
        return True
    n = len(points)
    moves = 0
    pre = 0
    for i in range(n):
        need = (x + points[i] - 1) // points[i]
        k = need - pre
        if i + 1 < n and k < 1:
            k = 1
        if k > 0:
            moves += 2 * k - 1
            if moves > m:
                return False
            pre = k - 1
        else:
            pre = 0
    return moves <= m


def maximize_the_minimum_game_score(points, m):
    biggest = max(points)
    lo, hi = 0, m * biggest
    while lo < hi:
        mid = lo + (hi - lo + 1) // 2
        if feasible(points, m, mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3449
    check = 0
    for _case in range(6):
        seed, r = next_random(seed)
        n = 40000 + r % 10001
        points = []
        for _i in range(n):
            seed, r = next_random(seed)
            points.append(500000 + r % 500001)
        check = (check * 131 + maximize_the_minimum_game_score(points, 1000000000)) % 1000000007
    print(f"6 queries: checksum {check}")


if __name__ == "__main__":
    main()
