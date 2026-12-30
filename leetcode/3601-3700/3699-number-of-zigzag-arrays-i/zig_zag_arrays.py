# LeetCode #3699: Number of ZigZag Arrays I
# -- the star arm mirrored in Python. Given
# n, l and r, count the arrays of length n
# with every element in [l, r], no two
# adjacent elements equal, and no three
# consecutive elements strictly increasing or
# strictly decreasing, modulo 10^9 + 7. Only
# the width m = r - l + 1 matters; by the
# complement symmetry down[i] = up[m - 1 - i],
# so one array and a suffix pass per round
# suffice and the answer is twice the sum.
# The output is byte-identical to the Kara
# arms.


def zig_zag_arrays(n, l, r):
    m = r - l + 1
    if n <= 0 or m <= 0:
        return 0
    if n == 1:
        return m % 1000000007
    up = [1] * m
    suf = [0] * (m + 1)
    for _round in range(1, n):
        run = 0
        for i in range(m - 1, -1, -1):
            run = (run + up[i]) % 1000000007
            suf[i] = run
        for j in range(m):
            up[j] = suf[m - j]
    total = 0
    for i in range(m):
        total = (total + up[i]) % 1000000007
    return (2 * total) % 1000000007


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    n = 3 + rng.next() % 58
    m = 2 + rng.next() % 29
    l = 1 + rng.next() % 1970
    return (n, l, l + m - 1)


def random_case(rng):
    n = 3 + rng.next() % 6
    m = 2 + rng.next() % 4
    l = 1 + rng.next() % 20
    return (n, l, l + m - 1)


def main():
    cases = [
        (3, 4, 5),
        (3, 1, 3),
        (3, 1, 2),
        (4, 1, 2),
        (5, 1, 2),
        (3, 1, 4),
        (4, 1, 3),
        (5, 1, 3),
        (6, 1, 3),
        (3, 1, 5),
        (4, 1, 4),
        (5, 1, 4),
        (10, 1, 2),
        (3, 10, 12),
        (4, 7, 9),
        (1, 1, 5),
        (2, 1, 5),
        (2, 1, 2),
        (6, 1, 4),
        (7, 1, 4),
        (8, 1, 3),
        (3, 1, 10),
        (4, 1, 10),
        (5, 1, 10),
        (10, 1, 10),
        (20, 1, 10),
        (100, 1, 100),
        (2000, 1, 2),
        (3, 1999, 2000),
    ]
    print(" ".join(
        str(zig_zag_arrays(n, l, r))
        for (n, l, r) in cases))
    rng = Lcg(3699)
    big = 0
    for _ in range(200):
        (n, l, r) = big_case(rng)
        big = fold(big, zig_zag_arrays(n, l, r))
    print(f"big case: checksum {big}")
    rng = Lcg(3699)
    check = 0
    for _ in range(1000):
        (n, l, r) = random_case(rng)
        check = fold(check,
                     zig_zag_arrays(n, l, r))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
