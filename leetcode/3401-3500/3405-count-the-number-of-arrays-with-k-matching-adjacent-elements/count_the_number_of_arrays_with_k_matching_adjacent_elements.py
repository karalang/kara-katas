#!/usr/bin/env python3
# LeetCode #3405: Count the Number of Arrays with K
# Matching Adjacent Elements -- Python mirror of the star
# arm: C(n - 1, k) * m * (m - 1) ^ (n - k - 1) modulo
# 1e9 + 7, the binomial from factorial and
# inverse-factorial tables precomputed up to n on every
# call, the inverse factorial seeded by Fermat's little
# theorem, and a hand square-and-multiply pow_mod.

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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        count_good_arrays(3, 2, 1),
        count_good_arrays(4, 2, 2),
        count_good_arrays(5, 2, 0),
        count_good_arrays(1, 1, 0),
        count_good_arrays(1, 100000, 0),
        count_good_arrays(2, 1, 1),
        count_good_arrays(2, 1, 0),
        count_good_arrays(2, 5, 0),
        count_good_arrays(2, 5, 1),
        count_good_arrays(3, 1, 2),
        count_good_arrays(3, 1, 1),
        count_good_arrays(3, 3, 0),
        count_good_arrays(3, 3, 1),
        count_good_arrays(3, 3, 2),
        count_good_arrays(4, 3, 1),
        count_good_arrays(5, 3, 2),
        count_good_arrays(6, 3, 2),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n at the constraint maximum with m = 1,
    # so the only array is all ones and every slot matches.
    print(f"big case: {count_good_arrays(100000, 1, 99999)}")
    # 2000 random cases: n in 1..8, m in 1..3, k in 0..n - 1,
    # small enough for the brute arm to enumerate.
    seed = 3405
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 8
        seed, r = next_random(seed)
        m = 1 + r % 3
        seed, r = next_random(seed)
        k = r % n
        check = fold_check(check, count_good_arrays(n, m, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
