#!/usr/bin/env python3
# LeetCode #3510 bench -- Python: the star
# arm (a heapq min-heap of (sum, left index)
# pairs over prev/next/alive linked-list
# arrays, a descent count, and lazy
# stale-entry validation) on 5 random cases
# of 100000 values in -1000000000..=1000000000
# from the LCG (seed 3510; each value
# combining two LCG outputs). Random signed
# values merge almost all the way down to
# one element, so each case does about
# 100000 merges. Generation is inside the
# timed region. The checksum folds in each
# answer.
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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def next_big(seed):
    seed, hi = next_random(seed)
    seed, lo = next_random(seed)
    return seed, (hi * 32768 + lo) % 2000000001 - 1000000000


def main():
    seed = 3510
    check = 0
    for _case in range(5):
        nums = []
        for _i in range(100000):
            seed, v = next_big(seed)
            nums.append(v)
        got = minimum_pair_removal(nums)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"5 random cases: checksum {check}")


if __name__ == "__main__":
    main()
