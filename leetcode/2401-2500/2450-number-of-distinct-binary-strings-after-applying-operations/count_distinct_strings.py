#!/usr/bin/env python3
# LeetCode #2450: Number of Distinct Binary Strings After
# Applying Operations -- Python mirror of the star arm:
# closed form 2^(n - k + 1) modulo 10^9 + 7 by binary
# exponentiation; only the length of s matters.


def count_distinct_strings(s, k):
    exp = len(s) - k + 1
    base = 2
    ans = 1
    while exp > 0:
        if exp % 2 == 1:
            ans = ans * base % 1000000007
        base = base * base % 1000000007
        exp //= 2
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append("1" if r % 2 == 1 else "0")
    seed, r = next_random(seed)
    k = 1 + r % n
    return seed, "".join(chars), k


def main():
    shown = [
        count_distinct_strings("1001", 3),
        count_distinct_strings("10110", 5),
        count_distinct_strings("0", 1),
        count_distinct_strings("1", 1),
        count_distinct_strings("00", 1),
        count_distinct_strings("00", 2),
        count_distinct_strings("101", 2),
        count_distinct_strings("101", 1),
        count_distinct_strings("101", 3),
        count_distinct_strings("0000", 2),
        count_distinct_strings("11111", 4),
        count_distinct_strings("010101", 3),
        count_distinct_strings("010101010101", 6),
        count_distinct_strings("0101010101010101", 1),
        count_distinct_strings("0101010101010101", 16),
        count_distinct_strings("1000000000000000", 15),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every binary string of length 1..8 (bit i
    # of the code is character i) under every k in 1..n
    check = 0
    total = 0
    for n in range(1, 9):
        for code in range(2 ** n):
            s = "".join("1" if code // (1 << i) % 2 == 1 else "0" for i in range(n))
            for k in range(1, n + 1):
                got = count_distinct_strings(s, k)
                total += got
                check = (check * 131 + got) % 1000000007
    print(f"big sweep: 3586 combos, {total} strings in all, checksum {check}")
    seed = 2450
    check = 0
    total = 0
    for _ in range(2000):
        seed, s, k = random_case(seed)
        got = count_distinct_strings(s, k)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} strings in all, checksum {check}")


if __name__ == "__main__":
    main()
