# LeetCode #1969 bench: 10^6 calls of the ★ arm, each on the `p` from 1 to
# 60 the checksum so far picks.

MOD = 1000000007


def power(base, e):
    # `base` to the power `e`, modulo `MOD`, by squaring
    result = 1
    b = base % MOD
    while e > 0:
        if e % 2 == 1:
            result = result * b % MOD
        b = b * b % MOD
        e //= 2
    return result


def min_non_zero_product(p):
    # the largest value times `2^p - 2` to the power of the number of
    # pairs, `2^(p - 1) - 1`
    top = (1 << p) - 1
    return top % MOD * power(top - 1, (1 << (p - 1)) - 1) % MOD


check = 0
for _ in range(1000000):
    check = (check * 31 + min_non_zero_product(check % 60 + 1)) % 1000000007
print(f"1000000 calls: checksum {check}")
