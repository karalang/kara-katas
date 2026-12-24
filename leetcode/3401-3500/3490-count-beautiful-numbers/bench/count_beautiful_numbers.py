#!/usr/bin/env python3
# LeetCode #3490 bench -- Python: the star arm
# (memoized recursive digit DP over the bound
# digits, state (pos, tight, started, has_zero,
# sum, capped prod), pow10 shortcut for started
# has_zero non-tight states, answer F(r) -
# F(l - 1)) on 50 random ranges from the LCG
# (seed 3490): each range draws l in [1, 10^9)
# and a width in [0, 10^8) from two LCG draws
# apiece (one draw tops out at 32767), r capped
# at 999999999. Generation is inside the timed
# region. The checksum folds in each answer as
# (check * 131 + got) % 1000000007.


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

def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3490
    check = 0
    for _case in range(50):
        seed, d1 = next_random(seed)
        seed, d2 = next_random(seed)
        l = 1 + (d1 * 32768 + d2) % 999999999
        seed, d3 = next_random(seed)
        seed, d4 = next_random(seed)
        width = (d3 * 32768 + d4) % 100000000
        r = l + width
        if r > 999999999:
            r = 999999999
        check = (check * 131 + beautiful_numbers(l, r)) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
