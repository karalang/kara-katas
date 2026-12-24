#!/usr/bin/env python3
# LeetCode #3461: Check If Digits Are Equal in String
# After Operations I -- Python mirror of the star arm:
# binomial coefficients modulo 10 via Lucas's theorem and
# the Chinese remainder theorem. After n - 2 rounds the two
# surviving digits are sum_i C(n - 2, i) * d[i] and
# sum_i C(n - 2, i) * d[i + 1] modulo 10; Lucas gives each
# coefficient mod 2 from the binary digits and mod 5 from
# the base-5 digits, and the CRT lift is b or b + 5,
# whichever has the right parity.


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


def fold_check(check, got):
    return (check * 131 + (1 if got else 0)) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n, dmod):
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(chr(ord("0") + r % dmod))
    return seed, "".join(chars)


def main():
    shown = [
        has_same_digits("3902"),
        has_same_digits("34789"),
        has_same_digits("000"),
        has_same_digits("001"),
        has_same_digits("123"),
        has_same_digits("121"),
        has_same_digits("999"),
        has_same_digits("1000"),
        has_same_digits("1313"),
        has_same_digits("5678"),
        has_same_digits("12345"),
        has_same_digits("11111"),
        has_same_digits("9009"),
        has_same_digits("0123456789"),
        has_same_digits("9876543210"),
    ]
    print(" ".join(str(x).lower() for x in shown))
    # the big line: "0123456789" repeated 10 times (100
    # digits, the constraint maximum), reducing to "60".
    print(f"big case: {str(has_same_digits('0123456789' * 10)).lower()}")
    # 2000 random cases: 3..40 digits drawn from 0..dmod - 1
    # with dmod in 2..10.
    seed = 3461
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 3 + r % 38
        seed, r = next_random(seed)
        dmod = 2 + r % 9
        seed, s = random_string(seed, n, dmod)
        check = fold_check(check, has_same_digits(s))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
