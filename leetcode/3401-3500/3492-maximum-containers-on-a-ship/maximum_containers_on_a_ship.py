#!/usr/bin/env python3
# LeetCode #3492: Maximum Containers on a Ship --
# Python mirror of the star arm: the closed form
# min(n * n, max_weight // w) -- the deck bound and
# the weight bound, both attainable at once.


def max_containers(n, w, max_weight):
    return min(n * n, max_weight // w)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        max_containers(2, 3, 15),
        max_containers(3, 5, 20),
        max_containers(1, 7, 6),
        max_containers(1, 1, 1),
        max_containers(1000, 1000, 1000000000),
        max_containers(1000, 1, 1000000000),
        max_containers(3, 4, 30),
        max_containers(10, 3, 299),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n in {10, 100, 1000} crossed with
    # w in 1..=10 and max_weight = 654321 - 23456 * w,
    # folding each answer into the checksum.
    big = 0
    for n in [10, 100, 1000]:
        for wt in range(1, 11):
            max_weight = 654321 - wt * 23456
            big = fold_check(big, max_containers(n, wt, max_weight))
    print(f"big case: checksum {big}")
    # 1000 random cases from the LCG (seed 3492):
    # n in 1..=50 and w in 1..=50 drawn first, then
    # max_weight composed from two draws and folded
    # into 1..=100000.
    seed = 3492
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 50
        seed, r = next_random(seed)
        wt = 1 + r % 50
        seed, hi = next_random(seed)
        seed, lo = next_random(seed)
        max_weight = (hi * 32768 + lo) % 100000 + 1
        check = fold_check(check, max_containers(n, wt, max_weight))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
