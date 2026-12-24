#!/usr/bin/env python3
# LeetCode #3519: Count Numbers with
# Non-Decreasing Digits -- Python mirror
# of the star arm: convert each decimal
# bound to base b by repeated division of
# its decimal digit vector, count the
# integers in [0, bound] with
# non-decreasing base-b digits with a
# tight / previous-digit / started digit
# DP (the tight path is one state; loose
# prefixes are tabled by previous digit,
# plus one not-started count), and answer
# F(r) - F(l - 1) modulo 1e9 + 7.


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


def random_case(seed):
    seed, x = next_random(seed)
    lo = x % 10000
    seed, x = next_random(seed)
    width = x % 101
    seed, x = next_random(seed)
    b = 2 + x % 9
    return seed, str(lo), str(lo + width), b


def multiply_add_small(digits, mul, add):
    carry = add
    for i in range(len(digits)):
        v = digits[i] * mul + carry
        digits[i] = v % 10
        carry = v // 10
    while carry > 0:
        digits.append(carry % 10)
        carry //= 10


def add_small(digits, add):
    out = list(digits)
    carry = add
    i = 0
    while carry > 0:
        if i == len(out):
            out.append(0)
        v = out[i] + carry % 10
        out[i] = v % 10
        carry = carry // 10 + v // 10
        i += 1
    return out


def sub_small(digits, sub):
    out = list(digits)
    borrow = sub
    i = 0
    while borrow > 0:
        d = borrow % 10
        borrow //= 10
        if out[i] >= d:
            out[i] -= d
        else:
            out[i] += 10 - d
            borrow += 1
        i += 1
    return out


def le_to_string(digits):
    top = len(digits) - 1
    while top > 0 and digits[top] == 0:
        top -= 1
    return "".join(str(digits[i])
                   for i in range(top, -1, -1))


def big_case():
    digits = [0]
    for i in range(210):
        d = 1 if i < 105 else 2
        multiply_add_small(digits, 3, d)
    return (le_to_string(sub_small(digits, 100)),
            le_to_string(add_small(digits, 99)), 3)


def main():
    cases = [
        ("23", "28", 8),
        ("2", "7", 2),
        ("0", "0", 2),
        ("0", "9", 10),
        ("10", "19", 10),
        ("20", "29", 10),
        ("1", "100", 10),
        ("0", "100", 2),
        ("8", "8", 8),
        ("9", "9", 8),
        ("100", "200", 3),
        ("0", "1000", 10),
        ("5", "5", 2),
        ("28", "23", 8),
    ]
    shown = [str(count_numbers(l, r, b))
             for l, r, b in cases]
    print(" ".join(shown))
    big_l, big_r, big_b = big_case()
    big_ans = count_numbers(big_l, big_r, big_b)
    print(f"big case: checksum "
          f"{(0 * 131 + big_ans) % 1000000007}")
    # 1000 random cases from the LCG (seed
    # 3519), generated as in random_case.
    seed = 3519
    check = 0
    for _case in range(1000):
        seed, l, r, b = random_case(seed)
        got = count_numbers(l, r, b)
        check = (check * 131 + got) % 1000000007
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
