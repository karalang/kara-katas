#!/usr/bin/env python3
# LeetCode #3510: Minimum Pair Removal to
# Sort Array II -- Python mirror of the star
# arm: a heapq min-heap of (sum, left index)
# pairs over prev/next/alive linked-list
# arrays, with a descent count and lazy
# stale-entry validation.
import heapq


def minimum_pair_removal(nums):
    n = len(nums)
    if n <= 1:
        return 0
    val = list(nums)
    prev = [i - 1 for i in range(n)]
    nxt = [i + 1 for i in range(n)]
    nxt[n - 1] = -1
    alive = [True] * n
    heap = []
    descents = 0
    for i in range(n - 1):
        if val[i] > val[i + 1]:
            descents += 1
        heap.append((val[i] + val[i + 1], i))
    heapq.heapify(heap)
    ops = 0
    while descents > 0:
        total, left = heapq.heappop(heap)
        if not alive[left]:
            continue
        right = nxt[left]
        if right < 0 or not alive[right]:
            continue
        if total != val[left] + val[right]:
            continue
        before = prev[left]
        after = nxt[right]
        if before >= 0 and val[before] > val[left]:
            descents -= 1
        if val[left] > val[right]:
            descents -= 1
        if after >= 0 and val[right] > val[after]:
            descents -= 1
        val[left] += val[right]
        alive[right] = False
        nxt[left] = after
        if after >= 0:
            prev[after] = left
        if before >= 0 and val[before] > val[left]:
            descents += 1
        if after >= 0 and val[left] > val[after]:
            descents += 1
        if before >= 0:
            heapq.heappush(
                heap, (val[before] + val[left], before))
        if after >= 0:
            heapq.heappush(
                heap, (val[left] + val[after], left))
        ops += 1
    return ops


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def next_big(seed):
    seed, hi = next_random(seed)
    seed, lo = next_random(seed)
    return seed, (hi * 32768 + lo) % 2000000001 - 1000000000


def main():
    cases = [
        [5, 2, 3, 1],
        [1, 2, 2],
        [1],
        [2, 1],
        [1, 2],
        [2, 2],
        [3, 2, 1],
        [-1, -2, -3],
        [-3, -2, -1],
        [1, 3, 2, 2],
        [10, -10, 10, -10],
        [1000000000, 1000000000],
        [1000000000, -1000000000, 1000000000],
        [-1000000000, 1000000000, -1000000000],
        [4, 3, 2, 1],
    ]
    shown = [minimum_pair_removal(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    # the big line: 60 values in
    # -1000000000..=1000000000 from the LCG
    # (seed 1234567; each value combining two
    # LCG outputs). 60 keeps the brute arm's
    # quadratic scan-and-splice feasible on
    # the same input.
    seed = 1234567
    big = []
    for _i in range(60):
        seed, v = next_big(seed)
        big.append(v)
    print(f"big case: checksum {fold_check(0, minimum_pair_removal(big))}")
    # 1000 random cases from the LCG (seed
    # 3510): length in 1..=9 drawn first, then
    # values in -10..=10. Small n keeps the
    # brute arm feasible on the identical
    # generation.
    seed = 3510
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 9
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(r % 21 - 10)
        check = fold_check(
            check, minimum_pair_removal(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
