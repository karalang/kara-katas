#!/usr/bin/env python3
# LeetCode #3530 bench -- Python: the
# star arm (forward bitmask DP over
# subsets) on 20 cases of n = 20 nodes,
# scores in 1..=100000 and an edge
# i -> j for i < j whenever the LCG draw
# (seed 3530) is 0 mod 16, so about a
# dozen edges per case and tens of
# thousands of reachable order ideals in
# each 2^20 table. Generation is inside
# the timed region. The checksum folds in
# each case's answer. Python keeps only
# the reachable masks, one popcount layer
# at a time in a dict, instead of
# scanning the whole 2^20 table; the
# transitions are the star arm's.


def max_profit(n, edges, score):
    if n == 0:
        return 0
    pre = [0] * n
    for u, v in edges:
        pre[v] |= 1 << u
    full = (1 << n) - 1
    dp = {0: 0}
    for pos in range(1, n + 1):
        nxt_dp = {}
        get = nxt_dp.get
        for mask, cur in dp.items():
            remaining = full ^ mask
            while remaining:
                bit = remaining & -remaining
                remaining ^= bit
                v = bit.bit_length() - 1
                if pre[v] & mask == pre[v]:
                    nxt = mask | bit
                    cand = cur + score[v] * pos
                    if cand > get(nxt, -1):
                        nxt_dp[nxt] = cand
        dp = nxt_dp
    return dp[full]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold_check(check, got):
    return (check * 131
            + got % 1000000007) % 1000000007


def main():
    n = 20
    seed = 3530
    check = 0
    for _case in range(20):
        score = []
        for _i in range(n):
            seed, r = next_random(seed)
            score.append(1 + r % 100000)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                seed, r = next_random(seed)
                if r % 16 == 0:
                    edges.append([i, j])
        check = fold_check(
            check, max_profit(n, edges, score))
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
