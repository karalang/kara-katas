#!/usr/bin/env python3
# LeetCode #3426 bench -- Python: the star arm (closed
# form with factorial and inverse-factorial tables
# rebuilt up to mn on every call) on 200 queries from
# the LCG, each with m in 100..1000, n = 100000 / m so
# mn is just under the 100000 constraint, and k in
# 2..mn. The checksum folds in each answer. Generation
# is inside the timed region.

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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3426
    check = 0
    for _q in range(200):
        seed, r = next_random(seed)
        m = 100 + r % 901
        n = 100000 // m
        seed, r = next_random(seed)
        k = 2 + r % (m * n - 1)
        got = distance_sum(m, n, k)
        check = (check * 131 + got) % 1000000007
    print(f"200 queries: checksum {check}")


if __name__ == "__main__":
    main()
