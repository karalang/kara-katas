#!/usr/bin/env python3
# LeetCode #1933 bench -- Python: the star arm (run-length index
# scan) on 200 rounds of run-structured strings of at least 50000
# chars from the LCG. Each round's first run is 2 mod 3 (length 2, 5
# or 8) when a drawn flag is set and 0 mod 3 (3, 6 or 9) otherwise,
# and every later run is 0 mod 3, with digits cycling 0..9 so runs
# never merge -- so the answer is exactly the flag, and the checksum
# varies from round to round.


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


def bench_string(seed):
    seed, r = next_random(seed)
    first = [2, 5, 8] if r % 2 == 1 else [3, 6, 9]
    rest = [3, 6, 9]
    parts = []
    total = 0
    digit = 0
    seed, r = next_random(seed)
    run = first[r % 3]
    parts.append(str(digit) * run)
    total += run
    digit = (digit + 1) % 10
    while total < 50000:
        seed, r = next_random(seed)
        run = rest[r % 3]
        parts.append(str(digit) * run)
        total += run
        digit = (digit + 1) % 10
    return seed, "".join(parts)


def main():
    seed = 1933
    check = 0
    for _ in range(200):
        seed, s = bench_string(seed)
        got = 1 if is_decomposable(s) else 0
        check = (check * 131 + got) % 1000000007
    print(f"200 rounds of 50000-char strings: checksum {check}")


if __name__ == "__main__":
    main()
