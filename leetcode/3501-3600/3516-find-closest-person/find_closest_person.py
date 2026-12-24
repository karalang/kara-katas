#!/usr/bin/env python3
# LeetCode #3516: Find Closest Person --
# Python mirror of the star arm: compare
# the absolute distances |x - z| and
# |y - z|; the smaller wins (1 or 2) and
# equality ties (0).


def find_closest_person(x, y, z):
    d1 = abs(x - z)
    d2 = abs(y - z)
    if d1 < d2:
        return 1
    if d2 < d1:
        return 2
    return 0


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    cases = [
        [2, 7, 4],
        [2, 5, 6],
        [1, 5, 3],
        [1, 1, 1],
        [1, 100, 1],
        [100, 1, 1],
        [100, 100, 1],
        [1, 2, 100],
        [2, 1, 100],
        [50, 50, 50],
        [1, 100, 50],
        [100, 1, 50],
        [99, 100, 100],
        [100, 99, 100],
        [1, 3, 2],
    ]
    shown = [find_closest_person(*c) for c in cases]
    print(" ".join(str(v) for v in shown))
    # the big line: 10000 triples, each
    # coordinate in 1..=100, from the LCG
    # (seed 1234567), every answer folded
    # into the checksum.
    seed = 1234567
    check = 0
    for _case in range(10000):
        seed, r = next_random(seed)
        x = 1 + r % 100
        seed, r = next_random(seed)
        y = 1 + r % 100
        seed, r = next_random(seed)
        z = 1 + r % 100
        check = fold_check(
            check, find_closest_person(x, y, z))
    print(f"big case: checksum {check}")
    # 1000 random cases from the LCG (seed
    # 3516): x, y, z each in 1..=100, drawn
    # in that order.
    seed = 3516
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        x = 1 + r % 100
        seed, r = next_random(seed)
        y = 1 + r % 100
        seed, r = next_random(seed)
        z = 1 + r % 100
        check = fold_check(
            check, find_closest_person(x, y, z))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
