#!/usr/bin/env python3
# LeetCode #3462: Maximum Sum With at Most K Elements --
# Python mirror of the star arm: sort each row descending,
# take its limits[i] prefix as that row's only candidates,
# and stream them through a min-heap capped at k entries
# (push each candidate, pop the smallest whenever the heap
# grows past k), leaving the k largest candidates overall.

import heapq


def max_sum(grid, limits, k):
    heap = []
    for row, limit in zip(grid, limits):
        for v in sorted(row, reverse=True)[:limit]:
            heapq.heappush(heap, v)
            if len(heap) > k:
                heapq.heappop(heap)
    return sum(heap)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


# A random case: n, m in 1..6, values in 0..20 (zeros and
# duplicates are common), each limit in 0..m, and k in
# 0..sum(limits), as the constraints require.
def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 6
    seed, r = next_random(seed)
    m = 1 + r % 6
    grid = []
    for _ in range(n):
        row = []
        for _ in range(m):
            seed, r = next_random(seed)
            row.append(r % 21)
        grid.append(row)
    limits = []
    total = 0
    for _ in range(n):
        seed, r = next_random(seed)
        limit = r % (m + 1)
        limits.append(limit)
        total += limit
    seed, r = next_random(seed)
    k = r % (total + 1)
    return seed, grid, limits, k


def main():
    shown = [
        max_sum([[1, 2], [3, 4]], [1, 2], 2),
        max_sum([[5, 3, 7], [8, 2, 6]], [2, 2], 3),
        max_sum([[5]], [0], 0),
        max_sum([[5]], [1], 1),
        max_sum([[0, 0], [0, 0]], [2, 2], 4),
        max_sum([[9, 1], [4, 6], [2, 8]], [1, 2, 1], 2),
        max_sum([[3, 3, 3], [1, 1, 1]], [3, 0], 2),
        max_sum([[10, 9, 8], [1, 1, 1]], [1, 3], 3),
        max_sum([[5, 4], [3, 2]], [2, 2], 0),
        max_sum([[100000, 100000], [100000, 100000]], [2, 2], 4),
        max_sum([[7, 7, 7]], [2], 2),
        max_sum([[1, 2, 3, 4]], [4], 2),
        max_sum([[8, 6, 4], [7, 5, 3], [9, 1, 1]], [2, 1, 1], 3),
        max_sum([[2], [9], [4]], [1, 0, 1], 2),
        max_sum([[6, 6], [6, 6]], [1, 1], 1),
        max_sum([[0, 5], [5, 0]], [2, 2], 3),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: a 500 x 500 grid (the constraint
    # maximum), cell (i, j) holding
    # ((i * 500 + j) * 2654435761) % 100000, every row's
    # limit 1 and k = 500, so the answer is the sum of the
    # 500 row maxima.
    grid = [[((i * 500 + j) * 2654435761) % 100000
             for j in range(500)] for i in range(500)]
    print(f"big case: {max_sum(grid, [1] * 500, 500)}")
    # 2000 random cases from the LCG, as random_case above.
    seed = 3462
    check = 0
    for _ in range(2000):
        seed, grid, limits, k = random_case(seed)
        check = fold_check(check, max_sum(grid, limits, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
