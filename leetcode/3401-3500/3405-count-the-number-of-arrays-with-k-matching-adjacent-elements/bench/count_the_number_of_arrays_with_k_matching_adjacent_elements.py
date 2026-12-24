#!/usr/bin/env python3
# LeetCode #3405 bench -- Python: the star arm (factorial
# and inverse-factorial tables precomputed up to n on
# every call, then C(n - 1, k) * m * (m - 1) ^
# (n - k - 1) mod 1e9 + 7) on 200 queries from the LCG,
# each at n = 100000 with m in 1..100000 and k in
# 0..99999, so every call rebuilds both 100001-entry
# tables. The checksum folds in each answer.

MOD = 1000000007


def pow_mod(base, exp):
    result = 1
    b = base % MOD
    e = exp
    while e > 0:
        if e % 2 == 1:
            result = result * b % MOD
        b = b * b % MOD
        e //= 2
    return result


def count_good_arrays(n, m, k):
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow_mod(fact[n], MOD - 2)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    comb = fact[n - 1] * inv_fact[k] % MOD * inv_fact[n - 1 - k] % MOD
    return comb * (m % MOD) % MOD * pow_mod(m - 1, n - k - 1) % MOD


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3405
    check = 0
    for _ in range(200):
        seed, r = next_random(seed)
        m = 1 + r % 100000
        seed, r = next_random(seed)
        k = r % 100000
        check = (check * 131 + count_good_arrays(100000, m, k)) % 1000000007
    print(f"200 queries: checksum {check}")


if __name__ == "__main__":
    main()
