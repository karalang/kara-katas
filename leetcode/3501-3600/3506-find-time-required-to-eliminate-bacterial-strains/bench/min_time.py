#!/usr/bin/env python3
# LeetCode #3506 bench -- Python: the star arm
# (a heapq min-heap repeatedly joining the two
# smallest finishing times a <= b into
# split_time + b) on 200 random cases of 10000
# strains with times in 1..=10000 and a split
# time in 1..=10000 from the LCG (seed 3506;
# per case the 10000 times are drawn first,
# then the split time). Generation is inside
# the timed region. The checksum folds in each
# answer.
import heapq


def min_time(time_req, split_time):
    heap = list(time_req)
    heapq.heapify(heap)
    while len(heap) > 1:
        heapq.heappop(heap)
        b = heapq.heappop(heap)
        heapq.heappush(heap, split_time + b)
    return heap[0]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3506
    check = 0
    for _case in range(200):
        times = []
        for _i in range(10000):
            seed, r = next_random(seed)
            times.append(1 + r % 10000)
        seed, r = next_random(seed)
        split = 1 + r % 10000
        got = min_time(times, split)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
