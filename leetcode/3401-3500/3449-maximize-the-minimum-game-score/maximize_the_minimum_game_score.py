#!/usr/bin/env python3
# LeetCode #3449: Maximize the Minimum Game
# Score -- Python mirror of the star arm: binary
# search on the answer with a greedy feasibility
# check. A minimum score of x needs index i
# visited at least ceil(x / points[i]) times.
# Sweep left to right: index i may already have
# `pre` visits from bouncing back from it while
# satisfying i - 1; k more visits (at least 1
# before the last index) cost 2k - 1 moves by
# bouncing i -> i + 1 -> i and leave k - 1 free
# visits on i + 1. At the last index k may be 0
# or negative -- the walk stops at n - 2.
# O(n log(m * max(points))) time, O(1) space.
# Outside the constraints, an empty array or
# m <= 0 answers 0, and a single game answers
# points[0].


def feasible(points, m, x):
    if x <= 0:
        return True
    n = len(points)
    moves = 0
    # visits already given to the current index
    # by bouncing back from it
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
    n = len(points)
    if n == 0 or m <= 0:
        return 0
    if n == 1:
        return points[0]
    biggest = max(points)
    if biggest <= 0:
        return 0
    lo, hi = 0, m * biggest
    while lo < hi:
        mid = lo + (hi - lo + 1) // 2
        if feasible(points, m, mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    f = maximize_the_minimum_game_score
    shown = [
        f([2, 4], 3),
        f([1, 2, 3], 5),
        f([1, 1], 1),
        f([1, 1], 3),
        f([5, 5], 1),
        f([5, 1], 3),
        f([1, 5], 3),
        f([3, 5, 4, 5], 7),
        f([1, 4, 4, 5, 1], 12),
        f([10, 1, 10], 5),
        f([2, 2, 2], 5),
        f([7], 1),
        f([], 3),
        f([4, 4], 0),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: 5000 games, points[i] is
    # (i * 7) % 9 + 1, m = 50000.
    big = [(i * 7) % 9 + 1 for i in range(5000)]
    print(f"big case: n=5000, m=50000, answer {f(big, 50000)}")
    # 2000 random cases: 2..8 games, points 1..6,
    # m 1..20.
    seed = 3449
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 7
        points = []
        for _i in range(n):
            seed, r = next_random(seed)
            points.append(1 + r % 6)
        seed, r = next_random(seed)
        m = 1 + r % 20
        check = fold_check(check, f(points, m))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
