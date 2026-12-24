#!/usr/bin/env python3
# LeetCode #3495: Minimum Operations to Make Array
# Elements Zero -- Python mirror of the star arm:
# closed-form prefix sums over the base-4 bands.
# ops(x) = k exactly on [4^(k-1), 4^k - 1]; k comes
# from the bit length, BAND_PREFIX[k - 1] totals the
# lower bands, and a query costs ceil(s / 2) for the
# single-reduction sum s = F(r) - F(l - 1).

POW4 = [
    1, 4, 16, 64, 256, 1024, 4096, 16384, 65536,
    262144, 1048576, 4194304, 16777216, 67108864,
    268435456,
]
BAND_PREFIX = [
    0, 3, 27, 171, 939, 4779, 23211, 109227,
    502443, 2271915, 10136235, 44739243, 195734187,
    850045611, 3668617899,
]


def prefix_ops(n):
    if n <= 0:
        return 0
    k = (n.bit_length() + 1) // 2
    return BAND_PREFIX[k - 1] + k * (n - POW4[k - 1] + 1)


def min_operations(queries):
    return sum(
        (prefix_ops(r) - prefix_ops(l - 1) + 1) // 2
        for l, r in queries
    )


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_queries(seed, count, l_mod, width_mod):
    queries = []
    for _i in range(count):
        seed, r = next_random(seed)
        l = 1 + r % l_mod
        seed, r = next_random(seed)
        queries.append([l, l + 1 + r % width_mod])
    return seed, queries


def main():
    shown = [
        min_operations([[1, 2], [2, 4]]),
        min_operations([[2, 6]]),
        min_operations([[1, 3]]),
        min_operations([[3, 4]]),
        min_operations([[4, 15]]),
        min_operations([[15, 16]]),
        min_operations([[16, 63]]),
        min_operations([[63, 64]]),
        min_operations([[1, 15]]),
        min_operations([[1, 16]]),
        min_operations([[1, 4]]),
        min_operations([[2, 3]]),
        min_operations([[6, 7]]),
        min_operations([[7, 8]]),
        min_operations([[100, 200]]),
        min_operations([[999999999, 1000000000]]),
        min_operations([[268435455, 268435456]]),
        min_operations([[268435456, 268435457]]),
        min_operations([[1, 2], [1, 2], [1, 2]]),
        min_operations([[1000000, 1000100]]),
        min_operations([[67108863, 67108864]]),
        min_operations([[1, 63]]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 10000 queries from the LCG
    # (seed 1234567), l in 1..=999999980 and width
    # in 1..=20, so r <= 10^9 and every band up to
    # k = 15 is hit, while the narrow widths keep
    # the brute arm's per-element division feasible.
    # The checksum folds in the answer.
    seed, queries = random_queries(1234567, 10000, 999999980, 20)
    print(f"big case: checksum {fold_check(0, min_operations(queries))}")
    # 1000 random cases from the LCG (seed 3495):
    # q in 1..=6 drawn first, then queries with l in
    # 1..=10000 and width in 1..=32 -- narrow ranges
    # at small l, so band boundaries (4, 16, 64,
    # 256, 1024, 4096) are crossed regularly and
    # odd/even single-operation totals both occur.
    seed = 3495
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        q = 1 + r % 6
        seed, queries = random_queries(seed, q, 10000, 32)
        check = fold_check(check, min_operations(queries))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
