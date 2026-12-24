#!/usr/bin/env python3
# LeetCode #3530: Maximum Profit from
# Valid Topological Order in DAG --
# Python mirror of the star arm: forward
# bitmask DP over subsets. dp[mask] is
# the best profit from placing exactly
# the nodes of mask in the first
# popcount(mask) positions; v may go
# next exactly when v is not in mask and
# every predecessor already is, earning
# score[v] * (popcount(mask) + 1).
# Masks are visited in increasing order,
# safe because setting one more bit
# always raises the mask's value.
# Unreachable masks keep the sentinel -1.
# The out-of-constraint n = 0 answers 0.


def max_profit(n, edges, score):
    if n == 0:
        return 0
    pre = [0] * n
    for u, v in edges:
        pre[v] |= 1 << u
    size = 1 << n
    dp = [-1] * size
    dp[0] = 0
    for mask in range(size):
        cur = dp[mask]
        if cur < 0:
            continue
        pos = mask.bit_count() + 1
        for v in range(n):
            bit = 1 << v
            if not mask & bit and \
                    pre[v] & mask == pre[v]:
                nxt = mask | bit
                cand = cur + score[v] * pos
                if cand > dp[nxt]:
                    dp[nxt] = cand
    return dp[size - 1]


def fold_check(check, got):
    return (check * 131
            + got % 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 8
    score = []
    for _i in range(n):
        seed, r = next_random(seed)
        score.append(1 + r % 20)
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            seed, r = next_random(seed)
            if r % 3 == 0:
                edges.append([i, j])
    return seed, n, edges, score


def big_case():
    n = 16
    seed = 1234567
    score = []
    for _i in range(n):
        seed, r = next_random(seed)
        score.append(1 + r % 100000)
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            seed, r = next_random(seed)
            if r % 3 == 0:
                edges.append([i, j])
    return n, edges, score


def main():
    ns = [2, 3, 1, 3, 4, 3, 4, 3,
          3, 2, 0, 5, 4, 2, 2]
    edge_cases = [
        [[0, 1]],
        [[0, 1], [0, 2]],
        [],
        [],
        [[0, 1], [1, 2], [2, 3]],
        [[2, 1], [1, 0]],
        [[0, 1], [0, 2], [1, 3], [2, 3]],
        [[0, 2]],
        [[0, 1], [0, 2]],
        [[1, 0]],
        [],
        [],
        [[0, 1], [2, 3]],
        [[0, 1], [0, 1]],
        [],
    ]
    score_cases = [
        [2, 3],
        [1, 6, 3],
        [5],
        [3, 1, 2],
        [4, 3, 2, 1],
        [10, 1, 1],
        [1, 10, 2, 100],
        [7, 7, 7],
        [100, 1, 2],
        [100, 1],
        [],
        [5, 4, 3, 2, 1],
        [1, 100, 2, 3],
        [2, 3],
        [100000, 100000],
    ]
    shown = []
    for i in range(len(ns)):
        shown.append(max_profit(
            ns[i], edge_cases[i],
            score_cases[i]))
    print(" ".join(str(x) for x in shown))
    big_n, big_edges, big_score = big_case()
    print(f"big case: checksum "
          f"{fold_check(0, max_profit(big_n, big_edges, big_score))}")
    # 1000 random cases from the LCG (seed
    # 3530), generated as in random_case,
    # each answer folded in by fold_check.
    seed = 3530
    check = 0
    for _case in range(1000):
        seed, n, edges, score = \
            random_case(seed)
        check = fold_check(
            check, max_profit(n, edges, score))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
