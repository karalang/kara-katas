# LeetCode #3700: Number of ZigZag Arrays II
# -- the star arm mirrored in Python. Given
# n, l and r, count arrays of length n with
# values in [l, r], no two adjacent equal
# and no three consecutive strictly
# increasing or strictly decreasing, modulo
# 1000000007. Only m = r - l + 1 matters.
# By the up/down symmetry B[y] = A[m-1-y],
# the up-counts evolve by the fixed matrix
# T[y][z] = 1 exactly when y + z > m - 1;
# A starts as A[y] = y at length 2, T^(n-2)
# is applied by binary exponentiation, and
# the answer is 2 * sum(A). The output is
# byte-identical to the Kara arms.


def mat_mul(a, b, m):
    c = [[0] * m for _ in range(m)]
    for i in range(m):
        row = c[i]
        for k in range(m):
            aik = a[i][k]
            if aik:
                bk = b[k]
                for j in range(m):
                    row[j] = (row[j]
                              + aik * bk[j]) \
                        % 1000000007
    return c


def zigzag_arrays_ii(n, l, r):
    m = r - l + 1
    if n <= 0 or m <= 0:
        return 0
    if n == 1:
        return m % 1000000007
    base = [[1 if y + z > m - 1 else 0
             for z in range(m)]
            for y in range(m)]
    vec = list(range(m))
    e = n - 2
    while e > 0:
        if e & 1:
            vec = [sum(base[i][k] * vec[k]
                       for k in range(m))
                   % 1000000007
                   for i in range(m)]
        e >>= 1
        if e > 0:
            base = mat_mul(base, base, m)
    return (2 * sum(vec)) % 1000000007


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
    n = 30 + rng.next() % 171
    m = 4 + rng.next() % 8
    l = 1 + rng.next() % 20
    return (n, l, l + m - 1)


def random_case(rng):
    n = 1 + rng.next() % 14
    m = 1 + rng.next() % 9
    l = 1 + rng.next() % 20
    return (n, l, l + m - 1)


def main():
    cases = [
        (3, 4, 5),
        (3, 1, 3),
        (3, 1, 2),
        (4, 1, 2),
        (4, 1, 3),
        (5, 1, 3),
        (6, 1, 4),
        (7, 2, 6),
        (10, 1, 5),
        (3, 1, 75),
        (4, 1, 75),
        (5, 10, 20),
        (1, 1, 75),
        (2, 1, 75),
        (1, 7, 7),
        (3, 75, 75),
        (0, 1, 3),
        (3, 5, 4),
        (-2, 1, 3),
        (100, 1, 10),
        (1000, 1, 2),
        (50, 3, 12),
    ]
    print(" ".join(
        str(zigzag_arrays_ii(n, l, r))
        for n, l, r in cases))
    rng = Lcg(3700)
    big = 0
    for _ in range(200):
        big = fold(big, zigzag_arrays_ii(
            *big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3700)
    check = 0
    for _ in range(1000):
        check = fold(check, zigzag_arrays_ii(
            *random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
