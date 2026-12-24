#!/usr/bin/env python3
# LeetCode #2548 bench -- Python: the star arm (exact
# cross-multiplication sort by unit price, greedy fill)
# on 20 random cases from the LCG: 1..32768 items each,
# price and weight 1..10000, capacity half the total
# weight so about half the items are taken and the sort
# is the work.

import math
from functools import cmp_to_key


def _before(a, b):
    left = b[0] * a[1]
    right = a[0] * b[1]
    if left != right:
        return -1 if left < right else 1
    if a[0] != b[0]:
        return -1 if b[0] < a[0] else 1
    if a[1] != b[1]:
        return -1 if a[1] < b[1] else 1
    return 0


def max_price(items, capacity):
    if capacity < 0:
        return -1.0
    if capacity == 0:
        return 0.0
    ordered = sorted(items, key=cmp_to_key(_before))
    remaining = capacity
    ans = 0.0
    for price, weight in ordered:
        if remaining == 0:
            break
        take = min(weight, remaining)
        ans += take * price / weight
        remaining -= take
    return -1.0 if remaining > 0 else ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def scaled(ans):
    if ans < 0:
        return -1
    return math.floor(ans * 100000.0 + 0.5)


def main():
    seed = 2548
    check = 0
    for _ in range(20):
        seed, r = next_random(seed)
        n = 1 + r % 32768
        items = []
        total_weight = 0
        for _ in range(n):
            seed, r = next_random(seed)
            price = 1 + r % 10000
            seed, r = next_random(seed)
            weight = 1 + r % 10000
            total_weight += weight
            items.append([price, weight])
        got = scaled(max_price(items, total_weight // 2))
        check = (check * 131 + got) % 1000000007
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()
