#!/usr/bin/env python3
# LeetCode #1999: Smallest Greater Multiple Made of Two Digits --
# Python mirror of the star arm: breadth-first search over the
# values themselves, seeded with the distinct nonzero digits in
# ascending order, children appended in ascending digit order
# within the 2147483647 cap, so values leave the queue in
# increasing numeric order and the first one strictly greater
# than k and a multiple of k is the answer.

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
    shown = [
        smallest_greater_multiple_two_digits(4, 0, 4),
        smallest_greater_multiple_two_digits(7, 1, 2),
        smallest_greater_multiple_two_digits(5, 0, 0),
        smallest_greater_multiple_two_digits(1, 1, 2),
        smallest_greater_multiple_two_digits(2, 1, 2),
        smallest_greater_multiple_two_digits(3, 0, 1),
        smallest_greater_multiple_two_digits(6, 2, 4),
        smallest_greater_multiple_two_digits(8, 0, 8),
        smallest_greater_multiple_two_digits(9, 9, 0),
        smallest_greater_multiple_two_digits(10, 9, 9),
        smallest_greater_multiple_two_digits(1000, 1, 0),
        smallest_greater_multiple_two_digits(999, 9, 9),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every k in 1..1000 against ten digit pairs
    # (p, (3p + 1) % 10) for p in 0..9 -- 10000 combos. The checksum
    # folds in got + 1, so a -1 answer contributes 0 rather than
    # dragging the running checksum negative.
    check = 0
    found = 0
    for k in range(1, 1001):
        for p in range(10):
            got = smallest_greater_multiple_two_digits(k, p, (p * 3 + 1) % 10)
            if got > 0:
                found += 1
            check = (check * 131 + got + 1) % 1000000007
    print(f"big sweep: 10000 combos, {found} found, checksum {check}")
    seed = 1999
    check = 0
    found = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        k = 1 + r % 1000
        seed, r = next_random(seed)
        d1 = r % 10
        seed, r = next_random(seed)
        d2 = r % 10
        got = smallest_greater_multiple_two_digits(k, d1, d2)
        if got > 0:
            found += 1
        check = (check * 131 + got + 1) % 1000000007
    print(f"2000 random cases: {found} found, checksum {check}")


if __name__ == "__main__":
    main()
