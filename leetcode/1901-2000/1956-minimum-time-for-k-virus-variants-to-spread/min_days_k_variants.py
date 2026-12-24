#!/usr/bin/env python3
# LeetCode #1956: Minimum Time For K Virus Variants to Spread --
# Python mirror of the star arm: enumerate every cell of the points'
# bounding box (clamping a cell into the box never increases a
# distance) and take the smallest k-th smallest Manhattan distance,
# sorted in a reused buffer and read at index k - 1.


def min_days_k_variants(points, k):
    min_x = min(p[0] for p in points)
    max_x = max(p[0] for p in points)
    min_y = min(p[1] for p in points)
    max_y = max(p[1] for p in points)
    dist = [0] * len(points)
    best = 1000000
    for x in range(min_x, max_x + 1):
        for y in range(min_y, max_y + 1):
            for i in range(len(points)):
                dist[i] = abs(x - points[i][0]) + abs(y - points[i][1])
            dist.sort()
            if dist[k - 1] < best:
                best = dist[k - 1]
    return best


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def big_case(seed):
    points = []
    for _ in range(50):
        seed, r = next_random(seed)
        x = 1 + r % 100
        seed, r = next_random(seed)
        y = 1 + r % 100
        points.append([x, y])
    seed, r = next_random(seed)
    return seed, points, 1 + r % 50


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 10
    points = []
    for _ in range(n):
        seed, r = next_random(seed)
        x = 1 + r % 16
        seed, r = next_random(seed)
        y = 1 + r % 16
        points.append([x, y])
    seed, r = next_random(seed)
    return seed, points, 1 + r % n


def main():
    shown = [
        min_days_k_variants([[1, 1], [6, 1]], 2),
        min_days_k_variants([[3, 3], [1, 2], [9, 2]], 2),
        min_days_k_variants([[3, 3], [1, 2], [9, 2]], 3),
        min_days_k_variants([[5, 5], [5, 5], [9, 9]], 2),
        min_days_k_variants([[7, 7]], 1),
        min_days_k_variants([[1, 1], [1, 3]], 2),
        min_days_k_variants([[1, 1], [2, 2]], 2),
        min_days_k_variants([[1, 100], [100, 1]], 2),
        min_days_k_variants([[1, 1], [100, 100], [100, 1], [1, 100]], 4),
        min_days_k_variants([[1, 1], [3, 1], [5, 1]], 3),
        min_days_k_variants([[4, 4], [4, 4], [4, 4]], 3),
        min_days_k_variants([[1, 1], [3, 1], [5, 1]], 2),
    ]
    print(" ".join(str(d) for d in shown))
    seed = 1956
    seed, big, big_k = big_case(seed)
    print(f"big case: 50 points, k {big_k}, {min_days_k_variants(big, big_k)} days")
    check = 0
    zeros = 0
    for _ in range(2000):
        seed, points, k = random_case(seed)
        got = min_days_k_variants(points, k)
        if got == 0:
            zeros += 1
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {zeros} zero-day, checksum {check}")


if __name__ == "__main__":
    main()
