#!/usr/bin/env python3
# LeetCode #3560: Find Minimum Log
# Transportation Cost -- Python mirror
# of the star arm: the closed form on
# the longer log x = max(n, m), 0 when
# x <= k and k * (x - k) otherwise (the
# product a * (x - a) over legal cuts
# a in [x - k, k] is concave, so the
# minimum is at an endpoint). Output
# is byte-identical to the Kara arms.


def min_cutting_cost(n, m, k):
    x = max(n, m)
    if x <= k:
        return 0
    return k * (x - k)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    k = 2 + draw % 59
    seed, draw = next_random(seed)
    mode = draw % 3
    if mode == 0:
        seed, draw = next_random(seed)
        n = 1 + draw % k
        seed, draw = next_random(seed)
        m = 1 + draw % k
    elif mode == 1:
        seed, draw = next_random(seed)
        n = k + 1 + draw % k
        seed, draw = next_random(seed)
        m = 1 + draw % k
    else:
        seed, draw = next_random(seed)
        n = 1 + draw % k
        seed, draw = next_random(seed)
        m = k + 1 + draw % k
    return seed, (n, m, k)


def fold_check(check, got):
    return (check * 131 + got % 1000000007 + 1) % 1000000007


def main():
    cases = [
        (6, 5, 5), (4, 4, 6), (1, 1, 2),
        (2, 2, 2), (3, 1, 2), (4, 1, 2),
        (4, 2, 2), (1, 4, 2), (5, 5, 5),
        (6, 1, 5), (10, 5, 5), (9, 1, 5),
        (7, 3, 4), (8, 2, 5),
        (101, 50, 100), (200, 100, 100),
    ]
    shown = [min_cutting_cost(n, m, k)
             for (n, m, k) in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for k in [2, 3, 4, 5, 7, 10, 25, 50,
              100, 250, 500, 1000]:
        for (n, m) in [(k, k), (2 * k, k),
                       (k, 2 * k), (k + 1, k),
                       (1, 2 * k - 1),
                       (2 * k - 1, k - 1),
                       (k - 1, k - 1)]:
            big = fold_check(
                big, min_cutting_cost(n, m, k))
    print(f"big case: checksum {big}")
    seed = 3560
    check = 0
    for _case in range(1000):
        seed, (n, m, k) = random_case(seed)
        check = fold_check(
            check, min_cutting_cost(n, m, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
