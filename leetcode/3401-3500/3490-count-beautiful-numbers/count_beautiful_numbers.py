#!/usr/bin/env python3
# LeetCode #3490: Count Beautiful Numbers --
# Python mirror of the star arm: memoized
# recursive digit DP over the bound digits with
# state (pos, tight, started, has_zero, sum,
# prod), a pow10 shortcut for started has_zero
# non-tight states (every completion has product
# 0), and the product capped by dividing out
# prime exponents beyond 2^6, 3^4, 5^2, 7^2,
# which cannot affect divisibility by a digit
# sum of at most 81. Answer is F(r) - F(l - 1).


def cap_product(prod):
    p = prod
    if p == 0:
        return 0
    while p % 128 == 0:
        p //= 2
    while p % 243 == 0:
        p //= 3
    while p % 125 == 0:
        p //= 5
    while p % 343 == 0:
        p //= 7
    return p


def count_upto_rec(digits, pos, tight, started, has_zero,
                   digit_sum, prod, memo):
    if pos == len(digits):
        if started and (has_zero or prod % digit_sum == 0):
            return 1
        return 0
    if started and has_zero and not tight:
        return 10 ** (len(digits) - pos)
    key = (pos, started, has_zero, digit_sum, prod)
    if not tight and key in memo:
        return memo[key]
    limit = digits[pos] if tight else 9
    total = 0
    for d in range(limit + 1):
        next_tight = tight and d == limit
        if not started and d == 0:
            total += count_upto_rec(
                digits, pos + 1, next_tight, False, False,
                0, 1, memo)
        elif not started:
            total += count_upto_rec(
                digits, pos + 1, next_tight, True, False,
                d, d, memo)
        elif d == 0:
            total += count_upto_rec(
                digits, pos + 1, next_tight, True, True,
                digit_sum, 0, memo)
        else:
            total += count_upto_rec(
                digits, pos + 1, next_tight, True, has_zero,
                digit_sum + d, cap_product(prod * d), memo)
    if not tight:
        memo[key] = total
    return total


def count_upto(x):
    if x <= 0:
        return 0
    digits = []
    rest = x
    while rest > 0:
        digits.append(rest % 10)
        rest //= 10
    digits.reverse()
    return count_upto_rec(digits, 0, True, False, False, 0, 1, {})


def beautiful_numbers(l, r):
    return count_upto(r) - count_upto(l - 1)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        beautiful_numbers(10, 20),
        beautiful_numbers(1, 15),
        beautiful_numbers(1, 1),
        beautiful_numbers(1, 9),
        beautiful_numbers(10, 10),
        beautiful_numbers(11, 11),
        beautiful_numbers(22, 22),
        beautiful_numbers(100, 100),
        beautiful_numbers(101, 101),
        beautiful_numbers(111, 111),
        beautiful_numbers(123, 123),
        beautiful_numbers(1, 100),
        beautiful_numbers(19, 19),
        beautiful_numbers(36, 36),
        beautiful_numbers(100000000, 100000000),
        beautiful_numbers(999999999, 999999999),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: the last 200000 numbers below
    # the constraint maximum (r < 10^9), wide enough
    # that the brute arm's literal scan is real work
    # while the digit DP answers from two F calls.
    print(f"big case: checksum {fold_check(0, beautiful_numbers(999800000, 999999999))}")
    # 1000 random cases from the LCG (seed 3490):
    # l in 1..=5000 and a width in 0..500, so the
    # brute arm's literal scan finishes while the
    # ranges still cross hundreds and thousands
    # boundaries and zero digits are common.
    seed = 3490
    check = 0
    for _case in range(1000):
        seed, draw = next_random(seed)
        l = 1 + draw % 5000
        seed, draw = next_random(seed)
        r = l + draw % 500
        check = fold_check(check, beautiful_numbers(l, r))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
