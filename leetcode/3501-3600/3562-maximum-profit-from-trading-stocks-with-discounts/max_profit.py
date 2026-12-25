#!/usr/bin/env python3
# LeetCode #3562: Maximum Profit from
# Trading Stocks with Discounts --
# Python mirror of the star arm:
# recursive tree DP with knapsack
# profile merging. Each employee
# returns two profiles over the
# budget (most profit in the subtree
# spending at most b), one for a boss
# who did not buy (full price) and
# one for a boss who did (half price,
# floored); children are merged from
# their full-price profiles for the
# skip row and from their discounted
# profiles for the buy row. Output is
# byte-identical to the Kara arms.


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


def random_case(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 9
    hierarchy = []
    for i in range(2, n + 1):
        seed, draw = next_random(seed)
        hierarchy.append([1 + draw % (i - 1), i])
    present = []
    for _ in range(n):
        seed, draw = next_random(seed)
        present.append(1 + draw % 12)
    future = []
    for _ in range(n):
        seed, draw = next_random(seed)
        future.append(1 + draw % 16)
    seed, draw = next_random(seed)
    budget = 1 + draw % 24
    return seed, (n, present, future,
                  hierarchy, budget)


def big_case():
    n = 15
    seed = 1234567
    hierarchy = []
    for i in range(2, n + 1):
        seed, draw = next_random(seed)
        hierarchy.append([1 + draw % (i - 1), i])
    present = []
    for _ in range(n):
        seed, draw = next_random(seed)
        present.append(1 + draw % 20)
    future = []
    for _ in range(n):
        seed, draw = next_random(seed)
        future.append(1 + draw % 25)
    return n, present, future, hierarchy


def fold_check(check, got):
    return (check * 131 + got % 1000000007
            + 1) % 1000000007


def main():
    cases = [
        (2, [1, 2], [4, 3], [[1, 2]], 3),
        (2, [3, 4], [5, 8], [[1, 2]], 4),
        (3, [4, 6, 8], [7, 9, 11],
         [[1, 2], [1, 3]], 10),
        (3, [5, 2, 3], [8, 5, 6],
         [[1, 2], [2, 3]], 7),
        (1, [5], [9], [], 5),
        (1, [5], [3], [], 10),
        (1, [5], [9], [], 4),
        (2, [1, 1], [1, 10], [[1, 2]], 1),
        (2, [10, 20], [1, 30], [[1, 2]], 20),
        (3, [1, 50, 2], [2, 1, 10],
         [[1, 2], [2, 3]], 2),
        (4, [50, 3, 4, 5], [1, 7, 9, 10],
         [[1, 2], [1, 3], [1, 4]], 7),
        (2, [4, 6], [7, 9], [[1, 2]], 7),
        (2, [2, 10], [1, 9], [[1, 2]], 7),
        (4, [5, 3, 3, 3], [6, 6, 6, 6],
         [[1, 2], [2, 3], [3, 4]], 8),
        (4, [4, 4, 4, 4], [5, 8, 8, 8],
         [[1, 2], [1, 3], [1, 4]], 10),
        (2, [50, 50], [1, 1], [[1, 2]], 100),
        (1, [1], [50], [], 1),
        (3, [50, 2, 2], [1, 5, 5],
         [[1, 2], [2, 3]], 4),
    ]
    shown = [max_profit(*case)
             for case in cases]
    print(" ".join(str(x) for x in shown))
    big_n, big_present, big_future, \
        big_hierarchy = big_case()
    big = 0
    for budget in [1, 5, 10, 15, 20, 30, 40,
                   60, 90, 160]:
        big = fold_check(big, max_profit(
            big_n, big_present, big_future,
            big_hierarchy, budget))
    print(f"big case: checksum {big}")
    seed = 3562
    check = 0
    for _case in range(1000):
        seed, case = random_case(seed)
        check = fold_check(
            check, max_profit(*case))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
