#!/usr/bin/env python3
# LeetCode #1933: Check If String Is Decomposable Into Value-Equal
# Substrings --
# Python mirror of the star arm: scan the maximal runs of one digit
# by index; no run 1 mod 3 and exactly one run 2 mod 3.


def is_decomposable(s):
    n = len(s)
    twos = 0
    bad = 0
    i = 0
    while i < n:
        j = i + 1
        while j < n and s[j] == s[i]:
            j += 1
        run = j - i
        if run % 3 == 1:
            bad = 1
        if run % 3 == 2:
            twos += 1
        i = j
    return bad == 0 and twos == 1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def big_string(seed):
    lengths = [2, 3, 5, 6, 8, 9]
    parts = []
    total = 0
    digit = 0
    while total < 100000:
        seed, r = next_random(seed)
        run = lengths[r % 6]
        parts.append(str(digit) * run)
        total += run
        digit = (digit + 1) % 10
    return seed, "".join(parts)


def random_string(seed):
    seed, r = next_random(seed)
    runs = 1 + r % 8
    parts = []
    for _ in range(runs):
        seed, r = next_random(seed)
        run = 1 + r % 7
        seed, r = next_random(seed)
        digit = r % 10
        parts.append(str(digit) * run)
    return seed, "".join(parts)


def main():
    shown = [
        is_decomposable("000111000"),
        is_decomposable("00011111222"),
        is_decomposable("011100022233"),
        is_decomposable("11"),
        is_decomposable("111"),
        is_decomposable("11111"),
        is_decomposable("1111"),
        is_decomposable("1"),
        is_decomposable("11111111"),
        is_decomposable("11222"),
        is_decomposable("1122"),
    ]
    print(" ".join(str(b).lower() for b in shown))
    seed = 1933
    seed, big = big_string(seed)
    print(f"big string: {len(big)} chars, {str(is_decomposable(big)).lower()}")
    check = 0
    wins = 0
    for _ in range(2000):
        seed, s = random_string(seed)
        got = 1 if is_decomposable(s) else 0
        wins += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {wins} decomposable, checksum {check}")


if __name__ == "__main__":
    main()
