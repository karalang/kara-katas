#!/usr/bin/env python3
# Bench for LeetCode #3612: the star
# arm on 1000 strings generated in
# the loop from the LCG seeded 3612
# -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state
# / 65536 -- continuing across
# cases. Each string is 4 + draw % 3
# lowercase letters (each letter a
# draw modulo 26), then fourteen '#'
# operations with a '%' interleaved
# after the fifth and tenth '#', for
# a length of 20..22. The fourteen
# doublings grow the 4..6 starting
# letters to a result of
# 65536..98304 characters, and the
# two reversals exercise the star
# arm's lazy flag at large sizes:
# '#' materializes the logical order
# and duplicates it, '%' itself is
# O(1). Generation is inside the
# timed region for every
# implementation. The sink folds
# each result's length and the
# character codes at positions 0,
# len/4, len/2, 3*len/4 and len-1,
# each as check = (check * 131 +
# value) % 1000000007, and prints
# "1000 cases: checksum N".

from collections import deque


def process_str(s):
    d = deque()
    rev = False
    for c in s:
        if c == "*":
            if d:
                if rev:
                    d.popleft()
                else:
                    d.pop()
        elif c == "#":
            if rev:
                d = deque(reversed(d))
                rev = False
            d.extend(list(d))
        elif c == "%":
            rev = not rev
        elif rev:
            d.appendleft(c)
        else:
            d.append(c)
    if rev:
        return "".join(reversed(d))
    return "".join(d)


def fold(check, val):
    return (check * 131 + val) \
        % 1000000007


def main():
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    state = 3612
    check = 0
    for _case in range(1000):
        state = (state * 1103515245
                 + 12345) % 2147483648
        letters = 4 + (state // 65536) % 3
        cs = []
        for _i in range(letters):
            state = (state * 1103515245
                     + 12345) % 2147483648
            cs.append(alphabet[
                (state // 65536) % 26])
        for k in range(1, 15):
            cs.append("#")
            if k == 5 or k == 10:
                cs.append("%")
        ans = process_str("".join(cs))
        n = len(ans)
        check = fold(check, n)
        for pos in (0, n // 4, n // 2,
                    3 * n // 4, n - 1):
            check = fold(check,
                         ord(ans[pos]))
    print(f"1000 cases: checksum {check}")


if __name__ == "__main__":
    main()
