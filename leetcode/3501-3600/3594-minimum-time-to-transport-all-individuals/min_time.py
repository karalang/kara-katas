#!/usr/bin/env python3
# LeetCode #3594: Minimum Time to Transport
# All Individuals -- Python mirror of the
# star arm (Dijkstra over (mask, stage,
# side) states; see min_time.kara). Output
# is byte-identical to the Kara arms.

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


def quantize(answer):
    if answer < 0:
        return -1000
    return math.floor(answer * 1000.0 + 0.5)


def fold_answer(check, answer):
    return ((check * 131 + quantize(answer)
             + 1000) % 1000000007)


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = ((self.seed * 1103515245
                      + 12345) % 2147483648)
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 7
    k = 1 + rng.next() % 5
    m = 1 + rng.next() % 5
    time = [1 + rng.next() % 20
            for _ in range(n)]
    mul = [(50 + rng.next() % 151) / 100.0
           for _ in range(m)]
    return k, time, mul


def main():
    cases = [
        (1, [5], [1.0, 1.3]),
        (2, [2, 5, 8], [1.0, 1.5, 0.75]),
        (1, [10, 10], [2.0, 2.0]),
        (1, [7], [0.5]),
        (2, [3, 4], [1.0]),
        (1, [3, 4], [1.0]),
        (3, [1, 2, 3], [2.0, 0.5]),
        (2, [1, 100], [1.0, 1.0]),
        (2, [2, 3, 4], [1.0, 1.0, 1.0]),
        (2, [5, 5, 5], [1.0, 0.5]),
        (2, [1, 2, 4, 8],
         [1.0, 1.25, 0.75, 1.5]),
        (3, [10, 20, 30, 40], [0.5, 2.0]),
        (5, [6], [2.0, 2.0, 2.0]),
        (1, [], [1.0]),
        (4, [4, 4, 4, 4], [1.3]),
        (2, [9, 1, 1, 1], [1.0, 0.5, 1.5]),
        (2, [3, 7, 11], [0.75, 1.25]),
        (2, [8, 8], [0.5]),
        (2, [2, 9, 10], [1.0, 1.0]),
        (5, [15, 16, 17, 18, 19], [1.1, 0.9]),
    ]
    print(" ".join(
        f"{min_time(len(t), k, len(mu), t, mu):.5f}"
        for k, t, mu in cases))
    vals = [1, 3, 6]
    patterns = [[1.0], [1.0, 0.5],
                [1.5, 0.75, 1.25]]
    big = 0
    for code in range(81):
        time = []
        rest = code
        for _ in range(4):
            time.append(vals[rest % 3])
            rest //= 3
        for k in range(1, 4):
            for mul in patterns:
                big = fold_answer(big, min_time(
                    4, k, len(mul), time, mul))
    print(f"big case: checksum {big}")
    rng = Lcg(3594)
    check = 0
    for _ in range(1000):
        k, time, mul = random_case(rng)
        check = fold_answer(check, min_time(
            len(time), k, len(mul), time, mul))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
