#!/usr/bin/env python3
# LeetCode #3462 bench -- Python: the star arm (sort each
# row descending, stream its limits[i] prefix through a
# min-heap capped at k) on 100 random 200 x 200 grids
# from the LCG, values in 0..100000, every row's limit
# 100 and k = 5000. The checksum folds in each answer.

import heapq


def max_sum(grid, limits, k):
    heap = []
    for row, limit in zip(grid, limits):
        for v in sorted(row, reverse=True)[:limit]:
            heapq.heappush(heap, v)
            if len(heap) > k:
                heapq.heappop(heap)
    return sum(heap)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3462
    check = 0
    limits = [100] * 200
    for _case in range(100):
        grid = []
        for _i in range(200):
            row = []
            for _j in range(200):
                seed, r = next_random(seed)
                row.append(r % 100000)
            grid.append(row)
        check = (check * 131 + max_sum(grid, limits, 5000)) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()
