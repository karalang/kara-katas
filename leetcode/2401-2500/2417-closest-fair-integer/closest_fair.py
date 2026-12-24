#!/usr/bin/env python3
# LeetCode #2417: Closest Fair Integer --
# Python mirror of the star arm: constructive digit search.
# Odd digit count: the smallest fair integer of the next length
# (1, half zeros, half-minus-one ones). Even digit count: build
# digit by digit, smallest first, never below n, pruning when a
# parity count passes half; empty search means the smallest fair
# integer two lengths up.


def smallest_fair(length):
    half = length // 2
    value = 1
    for _ in range(half):
        value *= 10
    for _ in range(half - 1):
        value = value * 10 + 1
    return value


def build(digits, pos, tight, odds, evens, value):
    length = len(digits)
    half = length // 2
    if odds > half or evens > half:
        return None
    if pos == length:
        return value if odds == evens else None
    start = digits[pos] if tight else 0
    for d in range(start, 10):
        if pos == 0 and d == 0:
            continue
        found = build(digits, pos + 1, tight and d == digits[pos],
                      odds + d % 2, evens + (1 - d % 2), value * 10 + d)
        if found is not None:
            return found
    return None


def closest_fair(n):
    digits = []
    t = n
    while t > 0:
        digits.append(t % 10)
        t //= 10
    digits.reverse()
    length = len(digits)
    if length % 2 == 1:
        return smallest_fair(length + 1)
    found = build(digits, 0, True, 0, 0, 0)
    return found if found is not None else smallest_fair(length + 2)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    half = 1 + r % 4
    base = 1
    for _ in range(2 * half - 1):
        base *= 10
    seed, r = next_random(seed)
    return seed, base + r % (8 * base)


def main():
    shown = [
        closest_fair(1),
        closest_fair(2),
        closest_fair(10),
        closest_fair(11),
        closest_fair(21),
        closest_fair(98),
        closest_fair(99),
        closest_fair(100),
        closest_fair(403),
        closest_fair(1000),
        closest_fair(1001),
        closest_fair(1234),
        closest_fair(2221),
        closest_fair(999999999),
        closest_fair(1000000000),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every n from 1 to 2000
    check = 0
    total = 0
    for n in range(1, 2001):
        got = closest_fair(n)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"big sweep: 2000 values, {total} in all, checksum {check}")
    seed = 2417
    check = 0
    total = 0
    for _ in range(2000):
        seed, n = random_case(seed)
        got = closest_fair(n)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
