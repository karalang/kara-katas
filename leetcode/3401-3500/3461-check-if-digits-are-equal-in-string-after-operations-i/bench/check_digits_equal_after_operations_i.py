#!/usr/bin/env python3
# LeetCode #3461 bench -- Python: the star arm (binomial
# coefficients modulo 10 via Lucas's theorem mod 2 and
# mod 5, lifted by CRT) on 2000 random digit strings from
# the LCG, each 800..1600 digits -- far past the stated
# 100-digit constraint, which is where skipping the
# quadratic simulation pays. The checksum folds in each
# answer.


def small_binom(n, k):
    if k < 0 or k > n:
        return 0
    kk = n - k if k > n - k else k
    r = 1
    for t in range(1, kk + 1):
        r = r * (n - kk + t) // t
    return r


def binom_mod10(m, i):
    mod2 = 1 if (i & m) == i else 0
    mod5 = 1
    mm, ii = m, i
    while mm > 0 or ii > 0:
        md, id_ = mm % 5, ii % 5
        if id_ > md:
            mod5 = 0
            break
        mod5 = mod5 * small_binom(md, id_) % 5
        mm //= 5
        ii //= 5
    return mod5 if mod5 % 2 == mod2 else mod5 + 5


def has_same_digits(s):
    digits = [ord(ch) - ord("0") for ch in s]
    m = len(digits) - 2
    coeffs = [binom_mod10(m, i) for i in range(m + 1)]
    left = sum(c * d for c, d in zip(coeffs, digits)) % 10
    right = sum(c * d for c, d in zip(coeffs, digits[1:])) % 10
    return left == right


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3461
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 800 + r % 801
        chars = []
        for _i in range(n):
            seed, r = next_random(seed)
            chars.append(chr(ord("0") + r % 10))
        s = "".join(chars)
        check = (check * 131 + (1 if has_same_digits(s) else 0)) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
