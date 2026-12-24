#!/usr/bin/env python3
# LeetCode #3399: Smallest Substring With Identical
# Characters II -- Python mirror of the star arm: binary
# search the limit m. For m >= 2 a run of length L needs
# L // (m + 1) flips; for m == 1 the string must end up
# alternating, costing the cheaper alternating pattern.
# Runs come from itertools.groupby.

from itertools import groupby


def min_length(s, num_ops):
    n = len(s)
    if n == 0:
        return 0
    runs = [len(list(group)) for _char, group in groupby(s)]
    alt_flips = sum(1 for i in range(n)
                    if ord(s[i]) - 48 != i % 2)
    alt_flips = min(alt_flips, n - alt_flips)

    def feasible(limit):
        if limit == 1:
            return alt_flips <= num_ops
        return sum(length // (limit + 1)
                   for length in runs) <= num_ops

    lo, hi = 1, n
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 30
    seed, r = next_random(seed)
    num_ops = r % (n + 1)
    seed, r = next_random(seed)
    bit = r % 2
    chars = [str(bit)]
    for _ in range(1, n):
        seed, r = next_random(seed)
        if r % 3 == 0:
            bit = 1 - bit
        chars.append(str(bit))
    return seed, "".join(chars), num_ops


def main():
    examples = [
        ("000001", 1), ("0000", 2), ("0101", 0),
        ("", 0), ("0", 0), ("0", 1), ("00", 0), ("00", 1),
        ("000", 0), ("000", 1), ("0000", 1), ("00000", 1),
        ("000000", 1), ("000000", 2), ("00100", 1),
        ("0110", 1), ("0001000", 1), ("0001000", 2),
        ("111000111", 2),
    ]
    shown = [min_length(s, num_ops) for s, num_ops in examples]
    print(" ".join(str(x) for x in shown))
    print(f"big case: {min_length('0' * 240, 23)}")
    seed = 3399
    check = 0
    for _ in range(2000):
        seed, s, num_ops = random_case(seed)
        check = fold_check(check, min_length(s, num_ops))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
