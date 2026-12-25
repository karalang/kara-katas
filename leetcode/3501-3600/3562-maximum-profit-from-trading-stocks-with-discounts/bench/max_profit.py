#!/usr/bin/env python3
# LeetCode #3562 bench -- Python: the
# star arm (recursive tree DP with
# knapsack profile merging: each
# employee returns full-price and
# discounted budget profiles, children
# merged from the matching row) on 48
# cases at n = 160, budget = 80,
# generated in the loop from the LCG
# (seed 3562): each employee i >= 2
# draws a boss in 1..i (a random
# recursive tree), then present and
# future are drawn in 1..=50.
# Generation is inside the timed
# region. The checksum folds in every
# answer as check = (check * 131 +
# got % 1000000007 + 1) % 1000000007.


def merge_profiles(a, b, budget):
    merged = [0] * (budget + 1)
    for total in range(budget + 1):
        merged[total] = max(
            a[total - split] + b[split]
            for split in range(total + 1))
    return merged


def subtree_profiles(u, children, present,
                     future, budget):
    skip = [0] * (budget + 1)
    buy_children = [0] * (budget + 1)
    for v in children[u]:
        child_full, child_discounted = \
            subtree_profiles(v, children,
                             present, future,
                             budget)
        skip = merge_profiles(
            skip, child_full, budget)
        buy_children = merge_profiles(
            buy_children, child_discounted,
            budget)
    full = [0] * (budget + 1)
    discounted = [0] * (budget + 1)
    half = present[u] // 2
    for b in range(budget + 1):
        full[b] = skip[b]
        if b >= present[u]:
            full[b] = max(
                full[b],
                buy_children[b - present[u]]
                + future[u] - present[u])
        discounted[b] = skip[b]
        if b >= half:
            discounted[b] = max(
                discounted[b],
                buy_children[b - half]
                + future[u] - half)
    return full, discounted


def max_profit(n, present, future,
               hierarchy, budget):
    children = [[] for _ in range(n)]
    for boss, employee in hierarchy:
        children[boss - 1].append(employee - 1)
    root, _discounted = subtree_profiles(
        0, children, present, future, budget)
    return root[budget]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) \
        % 2147483648
    return seed, seed // 65536


def main():
    seed = 3562
    check = 0
    for _case in range(48):
        n = 160
        hierarchy = []
        for i in range(2, n + 1):
            seed, draw = next_random(seed)
            hierarchy.append(
                [1 + draw % (i - 1), i])
        present = []
        for _ in range(n):
            seed, draw = next_random(seed)
            present.append(1 + draw % 50)
        future = []
        for _ in range(n):
            seed, draw = next_random(seed)
            future.append(1 + draw % 50)
        got = max_profit(n, present, future,
                         hierarchy, 80)
        check = (check * 131
                 + got % 1000000007 + 1) \
            % 1000000007
    print(f"48 cases: checksum {check}")


if __name__ == "__main__":
    main()
