#!/usr/bin/env python3
# LeetCode #3506: Find Time Required to
# Eliminate Bacterial Strains -- Python mirror
# of the star arm: a heapq min-heap repeatedly
# joins the two smallest finishing times a <= b
# into split_time + b.
import heapq


def min_time(time_req, split_time):
    if not time_req:
        return 0
    heap = list(time_req)
    heapq.heapify(heap)
    while len(heap) > 1:
        heapq.heappop(heap)
        b = heapq.heappop(heap)
        heapq.heappush(heap, split_time + b)
    return heap[0]


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def next_big(seed):
    seed, hi = next_random(seed)
    seed, lo = next_random(seed)
    return seed, 1 + (hi * 32768 + lo) % 1000000000


def main():
    cases = [
        [10, 4, 5],
        [10, 4],
        [1],
        [5, 5],
        [5, 5],
        [1, 100],
        [100, 1, 1],
        [3, 3, 3, 3],
        [1, 2, 3, 4],
        [8, 7, 6, 5],
        [1000000000, 1000000000],
        [1, 1, 1],
        [2, 2, 2, 2, 2],
    ]
    splits = [
        2, 5, 7, 1, 10, 1, 1, 2, 10, 3,
        1000000000, 100, 1,
    ]
    shown = [
        min_time(cases[i], splits[i])
        for i in range(len(cases))
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 12 strains with times and a
    # split time in 1..=1000000000 from the LCG
    # (seed 1234567; the 12 times drawn first,
    # then the split time). 12 keeps the brute
    # arm's partition search feasible on the
    # same input.
    seed = 1234567
    big = []
    for _i in range(12):
        seed, v = next_big(seed)
        big.append(v)
    seed, big_split = next_big(seed)
    print(f"big case: checksum {fold_check(0, min_time(big, big_split))}")
    # 1000 random cases from the LCG (seed
    # 3506): length in 2..=8 drawn first, then
    # times in 1..=20, then a split time in
    # 1..=20. Small n keeps the brute arm's
    # exhaustive partition search feasible on
    # the identical generation.
    seed = 3506
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 2 + r % 7
        times = []
        for _i in range(n):
            seed, r = next_random(seed)
            times.append(1 + r % 20)
        seed, r = next_random(seed)
        split = 1 + r % 20
        check = fold_check(check, min_time(times, split))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
