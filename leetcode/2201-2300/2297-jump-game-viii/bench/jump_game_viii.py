#!/usr/bin/env python3
# LeetCode #2297 bench -- Python: the star arm (monotonic stacks
# build the at-most-two-edges-per-index jump graph, then Dijkstra
# with heapq) on 500 random cases from the LCG: n = 2000, values
# and costs in 0..999, interleaved draws.

import heapq


def min_cost(nums, costs):
    n = len(nums)
    if n <= 1:
        return 0
    next_ge = [-1] * n
    next_lt = [-1] * n
    ge_stack = []
    lt_stack = []
    for i in range(n - 1, -1, -1):
        while ge_stack and nums[ge_stack[-1]] < nums[i]:
            ge_stack.pop()
        if ge_stack:
            next_ge[i] = ge_stack[-1]
        ge_stack.append(i)
        while lt_stack and nums[lt_stack[-1]] >= nums[i]:
            lt_stack.pop()
        if lt_stack:
            next_lt[i] = lt_stack[-1]
        lt_stack.append(i)
    dist = [100000000000000] * n
    dist[0] = 0
    queue = [(0, 0)]
    while queue:
        d, u = heapq.heappop(queue)
        if d != dist[u]:
            continue
        if u == n - 1:
            return d
        for v in (next_ge[u], next_lt[u]):
            if v >= 0:
                nd = d + costs[v]
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(queue, (nd, v))
    return dist[n - 1]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2297
    check = 0
    for _ in range(500):
        nums = []
        costs = []
        for _ in range(2000):
            seed, r = next_random(seed)
            nums.append(r % 1000)
            seed, r = next_random(seed)
            costs.append(r % 1000)
        got = min_cost(nums, costs)
        check = (check * 131 + got) % 1000000007
    print(f"500 random cases: checksum {check}")


if __name__ == "__main__":
    main()
