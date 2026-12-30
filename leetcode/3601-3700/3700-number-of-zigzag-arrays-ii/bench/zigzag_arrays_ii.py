# Bench for LeetCode #3700: the star arm on 16
# cases generated in the loop. The LCG seeded
# 3700 -- state = (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536 -- continues
# across cases, and each case draws m uniform in
# 28..36 then n = 1000000000 - draw % 1000000,
# just below the n ceiling, with l = 1 and r =
# m. Each case runs the symmetry-reduced matrix
# exponentiation: the m by m matrix T[y][z] = 1
# exactly when y + z > m - 1, applied to the
# length-2 up-count vector A[y] = y by binary
# exponentiation over n - 2, answering 2 *
# sum(A) modulo 1000000007; generation is inside
# the timed region for every implementation. The
# sink folds each answer with fold(check, ans),
# where fold(check, v) = (check * 131 + v) %
# 1000000007, and prints "16 cases: checksum N".
#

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


def main():
    rng = Lcg(3700)
    check = 0
    for _ in range(16):
        m = 28 + rng.next() % 9
        n = 1000000000 - rng.next() % 1000000
        check = fold(check,
                     zigzag_arrays_ii(n, 1, m))
    print(f"16 cases: checksum {check}")


if __name__ == "__main__":
    main()
