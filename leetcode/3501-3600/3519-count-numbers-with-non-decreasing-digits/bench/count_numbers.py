#!/usr/bin/env python3
# LeetCode #3519 bench -- Python: the
# star arm (repeated string division to
# base b, then a tight / previous-digit /
# started digit DP, F(r) - F(l - 1)) on
# 400 queries. Each query draws two
# 100-digit decimal bounds from the LCG
# (seed 3519; first digit 1..9, then 99
# digits 0..9), orders them, then draws a
# base in 2..=10. Generation is inside
# the timed region for every
# implementation. The checksum folds each
# answer as check = (check * 131 + ans)
# % 1000000007.


def decimal_digits(s):
    return [ord(ch) - 48 for ch in s]


def is_zero_digits(digits):
    return len(digits) == 1 and digits[0] == 0


def divmod_small(digits, b):
    quotient = []
    rem = 0
    for d in digits:
        cur = rem * 10 + d
        q = cur // b
        rem = cur % b
        if quotient or q > 0:
            quotient.append(q)
    if not quotient:
        quotient.append(0)
    return quotient, rem


def to_base_digits(s, b):
    digits = decimal_digits(s)
    if is_zero_digits(digits):
        return digits
    reversed_digits = []
    while not is_zero_digits(digits):
        digits, rem = divmod_small(digits, b)
        reversed_digits.append(rem)
    return reversed_digits[::-1]


def decrement_decimal(s):
    digits = decimal_digits(s)
    i = len(digits) - 1
    while digits[i] == 0:
        digits[i] = 9
        i -= 1
    digits[i] -= 1
    start = 0
    while start + 1 < len(digits) \
            and digits[start] == 0:
        start += 1
    return "".join(str(d)
                   for d in digits[start:])


def bad_input(l, r, b):
    if b < 2 or b > 10:
        return True
    if len(l) == 0 or len(r) == 0:
        return True
    if len(l) != len(r):
        return len(l) > len(r)
    return l > r


def count_leq_digits(digits, b):
    loose = [0] * b
    not_started = 0
    tight_prev = 0
    tight_started = False
    tight_alive = True
    for lim in digits:
        next_loose = [0] * b
        next_not_started = not_started
        prefix = 0
        for d in range(b):
            prefix = (prefix + loose[d]) \
                % 1000000007
            ways = prefix
            if d >= 1:
                ways += not_started
            next_loose[d] = ways % 1000000007
        if tight_alive:
            for d in range(lim):
                if not tight_started:
                    if d == 0:
                        next_not_started += 1
                    else:
                        next_loose[d] += 1
                elif d >= tight_prev:
                    next_loose[d] += 1
        loose = next_loose
        not_started = next_not_started \
            % 1000000007
        if tight_alive:
            if not tight_started and lim == 0:
                pass
            elif not tight_started:
                tight_started = True
                tight_prev = lim
            elif lim >= tight_prev:
                tight_prev = lim
            else:
                tight_alive = False
    total = not_started
    for d in range(b):
        total = (total + loose[d]) % 1000000007
    if tight_alive:
        total = (total + 1) % 1000000007
    return total


def count_leq_string(s, b):
    return count_leq_digits(
        to_base_digits(s, b), b)


def count_numbers(l, r, b):
    if bad_input(l, r, b):
        return 0
    ans = count_leq_string(r, b)
    if l != "0":
        ans -= count_leq_string(
            decrement_decimal(l), b)
    return (ans + 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def gen_bound(seed):
    seed, x = next_random(seed)
    digits = [str(1 + x % 9)]
    for _i in range(99):
        seed, x = next_random(seed)
        digits.append(str(x % 10))
    return seed, "".join(digits)


def main():
    seed = 3519
    check = 0
    for _q in range(400):
        seed, l = gen_bound(seed)
        seed, r = gen_bound(seed)
        seed, x = next_random(seed)
        b = 2 + x % 9
        if r < l:
            ans = count_numbers(r, l, b)
        else:
            ans = count_numbers(l, r, b)
        check = (check * 131 + ans) % 1000000007
    print(f"400 queries: checksum {check}")


if __name__ == "__main__":
    main()
