#!/usr/bin/env python3
# LeetCode #3507: Minimum Pair Removal to
# Sort Array I -- Python mirror of the star
# arm: while some adjacent pair is out of
# order, merge the leftmost pair with the
# smallest sum (min over the pair indices
# keeps the first minimum).


def minimum_pair_removal(nums):
    a = list(nums)
    ops = 0
    while any(x > y for x, y in zip(a, a[1:])):
        i = min(range(len(a) - 1),
                key=lambda i: a[i] + a[i + 1])
        a[i] = a[i] + a[i + 1]
        del a[i + 1]
        ops += 1
    return ops


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    cases = [
        [5, 2, 3, 1],
        [1, 2, 2],
        [1],
        [],
        [2, 1],
        [1, 1],
        [3, 2, 1],
        [1, 3, 2],
        [-5, -1, -4],
        [1000, -1000, 1000, -1000],
        [4, 3, 2, 1],
        [-1000, 1000],
        [1000, -1000],
        [2, 2, 1, 1],
    ]
    shown = [minimum_pair_removal(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    # the big line: 50 values (the constraint
    # maximum length) in -1000..=1000 from the
    # LCG (seed 1234567).
    seed = 1234567
    big = []
    for _i in range(50):
        seed, r = next_random(seed)
        big.append(-1000 + r % 2001)
    print(f"big case: checksum "
          f"{fold_check(0, minimum_pair_removal(big))}")
    # 1000 random cases from the LCG (seed
    # 3507): length in 1..=8 drawn first, then
    # values in -5..=5, so ties for the minimum
    # pair sum are frequent.
    seed = 3507
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 8
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(-5 + r % 11)
        check = fold_check(
            check, minimum_pair_removal(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
