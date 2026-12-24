#!/usr/bin/env python3
# LeetCode #2417 bench -- Python: the star arm (constructive
# digit search) on 200000 random cases from the LCG,
# n in 1..1000000000 (the full constraint range).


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


def main():
    seed = 2417
    check = 0
    for _ in range(200000):
        seed, r = next_random(seed)
        n = 1 + r % 1000000000
        got = closest_fair(n)
        check = (check * 131 + got) % 1000000007
    print(f"200000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
