#!/usr/bin/env python3
# LeetCode #2450 bench -- Python: the star arm (closed form
# 2^(n - k + 1) by binary exponentiation) on 2000 random
# cases from the LCG: 1..10000 bits each, k uniform in 1..n.
# The arm itself only reads the length, so this mostly
# measures generating the strings.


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


def main():
    seed = 2450
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 10000
        chars = []
        for _ in range(n):
            seed, r = next_random(seed)
            chars.append("1" if r % 2 == 1 else "0")
        s = "".join(chars)
        seed, r = next_random(seed)
        k = 1 + r % n
        got = count_distinct_strings(s, k)
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
