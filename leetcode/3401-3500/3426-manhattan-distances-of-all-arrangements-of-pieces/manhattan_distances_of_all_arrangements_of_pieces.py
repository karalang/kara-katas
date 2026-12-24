#!/usr/bin/env python3
# LeetCode #3426: Manhattan Distances of All
# Arrangements of Pieces -- Python mirror of the star
# arm: C(mn - 2, k - 2) times the all-pairs Manhattan
# sum n^2*C(m + 1, 3) + m^2*C(n + 1, 3), the binomial
# read off factorial and inverse-factorial tables
# precomputed up to mn on every call. Python's
# three-argument pow is the modular exponentiation
# the Kara arm writes by hand.

MOD = 1000000007


def distance_sum(m, n, k):
    if k < 2 or k > m * n:
        return 0
    cells = m * n
    fact = [1] * (cells + 1)
    for i in range(1, cells + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (cells + 1)
    inv_fact[cells] = pow(fact[cells], MOD - 2, MOD)
    for i in range(cells, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    comb = fact[cells - 2] * inv_fact[k - 2] % MOD * inv_fact[cells - k] % MOD
    row_tri = (m + 1) * m * (m - 1) // 6
    col_tri = (n + 1) * n * (n - 1) // 6
    pair = (n * n % MOD) * (row_tri % MOD) + (m * m % MOD) * (col_tri % MOD)
    return comb * (pair % MOD) % MOD


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        distance_sum(2, 2, 2),
        distance_sum(1, 4, 3),
        distance_sum(1, 1, 1),
        distance_sum(2, 2, 1),
        distance_sum(1, 2, 2),
        distance_sum(2, 3, 2),
        distance_sum(2, 3, 3),
        distance_sum(2, 3, 6),
        distance_sum(3, 3, 2),
        distance_sum(3, 3, 4),
        distance_sum(1, 5, 5),
        distance_sum(5, 1, 3),
        distance_sum(4, 4, 8),
        distance_sum(1, 10, 2),
        distance_sum(10, 1, 10),
        distance_sum(3, 5, 7),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: a 4x5 grid with k = 10.
    print(f"big case: {distance_sum(4, 5, 10)}")
    # 2000 random cases: m and n in 1..4, k in 1..mn.
    seed = 3426
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        m = 1 + r % 4
        seed, r = next_random(seed)
        n = 1 + r % 4
        seed, r = next_random(seed)
        k = 1 + r % (m * n)
        check = fold_check(check, distance_sum(m, n, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
