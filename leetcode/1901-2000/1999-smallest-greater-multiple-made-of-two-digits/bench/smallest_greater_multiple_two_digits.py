#!/usr/bin/env python3
# LeetCode #1999 bench -- Python: the star arm (breadth-first
# search over the candidate values, seeded with the distinct
# nonzero digits in ascending order, children appended in
# ascending digit order within the 2147483647 cap) on 20000
# random cases from the LCG: k in 1..1000, both digits in 0..9.
# The checksum folds in got + 1, so a -1 answer contributes 0.

from collections import deque


def smallest_greater_multiple_two_digits(k, digit1, digit2):
    digits = sorted({digit1, digit2})
    queue = deque(d for d in digits if d != 0)
    while queue:
        v = queue.popleft()
        if v > k and v % k == 0:
            return v
        for d in digits:
            nxt = v * 10 + d
            if nxt <= 2147483647:
                queue.append(nxt)
    return -1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 1999
    check = 0
    for _ in range(20000):
        seed, r = next_random(seed)
        k = 1 + r % 1000
        seed, r = next_random(seed)
        d1 = r % 10
        seed, r = next_random(seed)
        d2 = r % 10
        got = smallest_greater_multiple_two_digits(k, d1, d2)
        check = (check * 131 + got + 1) % 1000000007
    print(f"20000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
