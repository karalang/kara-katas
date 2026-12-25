#!/usr/bin/env python3
# Bench for LeetCode #3594: the star arm on
# 50 cases of n = 9, k = 5, m = 5 (k and m
# at their ceilings; n = 12 makes the
# Python mirror take seconds per case, so
# the bench stops at 9), generated in the
# loop: for case c, time[i] = 1 + (c * 31 +
# i * 17) % 100 and mul[j] = (50 + (c * 37 +
# j * 53) % 151) / 100, hundredths in
# 0.50..2.00. Generation is inside the
# timed region for every implementation.
# The sink folds every answer quantized to
# thousandths -- q = -1000 for -1, else
# floor(answer * 1000 + 0.5) -- as check =
# (check * 131 + q + 1000) % 1000000007,
# and prints "50 cases: checksum N".
# Quantizing keeps the sink identical
# across implementations even if optimal
# schedules sum legs in different orders:
# every leg is a multiple of 0.01.


import heapq
import math


def min_time(n, k, m, time, mul):
    if n == 0:
        return 0.0
    masks = 1 << n
    full = masks - 1
    slowest = [0] * masks
    for mask in range(1, masks):
        i = 0
        while not mask & (1 << i):
            i += 1
        slowest[mask] = max(
            slowest[mask ^ (1 << i)], time[i])
    dist = [1e18] * (masks * m * 2)
    dist[0] = 0.0
    heap = [(0.0, 0)]
    while heap:
        d, state = heapq.heappop(heap)
        if d > dist[state]:
            continue
        side = state % 2
        stage = (state // 2) % m
        mask = state // (2 * m)
        if mask == full:
            return d
        if side == 0:
            remaining = full ^ mask
            group = remaining
            while group:
                if bin(group).count("1") <= k:
                    leg = (slowest[group]
                           * mul[stage])
                    next_stage = (
                        stage + math.floor(leg)
                    ) % m
                    nxt = (((mask | group) * m
                            + next_stage) * 2
                           + 1)
                    if d + leg < dist[nxt]:
                        dist[nxt] = d + leg
                        heapq.heappush(
                            heap, (d + leg, nxt))
                group = (group - 1) & remaining
        else:
            for i in range(n):
                if mask & (1 << i):
                    leg = time[i] * mul[stage]
                    next_stage = (
                        stage + math.floor(leg)
                    ) % m
                    nxt = (((mask ^ (1 << i)) * m
                            + next_stage) * 2)
                    if d + leg < dist[nxt]:
                        dist[nxt] = d + leg
                        heapq.heappush(
                            heap, (d + leg, nxt))
    return -1.0


def main():
    check = 0
    for c in range(50):
        time = [1 + (c * 31 + i * 17) % 100
                for i in range(9)]
        mul = [(50 + (c * 37 + j * 53) % 151)
               / 100.0 for j in range(5)]
        answer = min_time(9, 5, 5, time, mul)
        q = (-1000 if answer < 0 else
             math.floor(answer * 1000.0 + 0.5))
        check = ((check * 131 + q + 1000)
                 % 1000000007)
    print(f"50 cases: checksum {check}")


if __name__ == "__main__":
    main()
