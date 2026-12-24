#!/usr/bin/env python3
# LeetCode #2297: Jump Game VIII -- Python mirror of the star arm:
# monotonic stacks build the jump graph (from i, an ascending jump
# can only land on the next index at least nums[i], a descending
# jump only on the next index below nums[i]), then Dijkstra over
# that graph, landing on j paying costs[j].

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


def wide_random(seed):
    seed, hi = next_random(seed)
    seed, lo = next_random(seed)
    return seed, hi * 32768 + lo


def main():
    shown = [
        min_cost([3, 2, 4, 4, 1], [3, 7, 6, 4, 2]),
        min_cost([0, 1, 2], [1, 1, 1]),
        min_cost([5], [9]),
        min_cost([2, 1], [5, 7]),
        min_cost([3, 4, 2], [0, 100, 5]),
        min_cost([3, 2, 4], [0, 100, 5]),
        min_cost([4, 4, 4], [0, 10, 3]),
        min_cost([1, 3, 2, 4], [0, 5, 1, 6]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: one case at the constraints' largest n, values
    # and costs up to 100000 from the LCG (wide draws, interleaved)
    seed = 2297
    nums = []
    costs = []
    for _ in range(100000):
        seed, r = wide_random(seed)
        nums.append(r % 100001)
        seed, r = wide_random(seed)
        costs.append(r % 100001)
    print(f"big n=100000: {min_cost(nums, costs)}")
    # reset the seed so the random line is the same one the brute
    # arm prints (it cannot take the big case)
    seed = 2297
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        nums = []
        costs = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(r % 6)
            seed, r = next_random(seed)
            costs.append(r % 21)
        got = min_cost(nums, costs)
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
