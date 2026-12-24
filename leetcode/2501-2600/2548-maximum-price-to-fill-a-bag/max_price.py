#!/usr/bin/env python3
# LeetCode #2548: Maximum Price to Fill a Bag --
# Python mirror of the star arm: items sorted by unit
# price descending, ratios compared by cross-multiplication
# (ties by larger price, then smaller weight), then filled
# greedily, splitting at most the last item taken; -1 when
# the total weight cannot fill the bag.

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
    import math
    return math.floor(ans * 100000.0 + 0.5)


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 9
    items = []
    for _ in range(n):
        seed, rp = next_random(seed)
        seed, rw = next_random(seed)
        price = 10000 if rp % 16 == 0 else 1 + rp % 20
        weight = 1 if rw % 16 == 8 else 1 + rw % 20
        items.append([price, weight])
    seed, r = next_random(seed)
    capacity = 1 + r % 60
    return seed, items, capacity


def main():
    shown = [
        max_price([[50, 1], [10, 8]], 5),
        max_price([[100, 30]], 50),
        max_price([[60, 10], [100, 20], [120, 30]], 50),
        max_price([[10, 5]], 3),
        max_price([[10, 5]], 5),
        max_price([[10, 5]], 6),
        max_price([[1, 10000]], 10000),
        max_price([[10000, 1]], 1),
        max_price([[10000, 1], [1, 10000]], 10001),
        max_price([[3, 2], [5, 3], [7, 4]], 6),
        max_price([], 1),
        max_price([[5, 5]], 0),
        max_price([[5, 5]], -1),
        max_price([[2, 3], [3, 2]], 3),
        max_price([[7, 3], [7, 3]], 4),
        max_price([[1, 3]], 1),
        max_price([[1, 3]], 2),
        max_price([[8, 2], [9, 3], [4, 4]], 5),
    ]
    print(" ".join(f"{v:.5f}" for v in shown))
    # the big line: every list of 1..3 items with price and
    # weight each in 1..3 at every capacity 1..6
    check = 0
    total = 0
    for n in range(1, 4):
        for code in range(9 ** n):
            items = []
            rest = code
            for _ in range(n):
                kind = rest % 9
                items.append([1 + kind % 3, 1 + kind // 3])
                rest //= 9
            for capacity in range(1, 7):
                got = scaled(max_price(items, capacity))
                total += got
                check = (check * 131 + got) % 1000000007
    print(f"big sweep: 4914 combos, {total} scaled in all, checksum {check}")
    seed = 2548
    check = 0
    total = 0
    for _ in range(2000):
        seed, items, capacity = random_case(seed)
        got = scaled(max_price(items, capacity))
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} scaled in all, checksum {check}")


if __name__ == "__main__":
    main()
