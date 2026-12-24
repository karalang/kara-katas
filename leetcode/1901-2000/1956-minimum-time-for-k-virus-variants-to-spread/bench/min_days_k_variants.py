#!/usr/bin/env python3
# LeetCode #1956 bench -- Python: the star arm (bounding-box cells,
# k-th smallest distance by sorting a reused buffer) on 20 rounds of
# 50 points with coordinates in 1..100 from the LCG, k drawn from
# 1..50 after each round's points.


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


def main():
    seed = 1956
    check = 0
    for _ in range(20):
        points = []
        for _ in range(50):
            seed, r = next_random(seed)
            x = 1 + r % 100
            seed, r = next_random(seed)
            y = 1 + r % 100
            points.append([x, y])
        seed, r = next_random(seed)
        k = 1 + r % 50
        got = min_days_k_variants(points, k)
        check = (check * 131 + got) % 1000000007
    print(f"20 rounds of 50 points: checksum {check}")


if __name__ == "__main__":
    main()
