#!/usr/bin/env python3
# Bench for LeetCode #3614: the
# star arm on 50 queries, each a
# string of 100000 operations
# generated in the loop from the
# LCG seeded 3614 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state /
# 65536 -- continuing across
# queries. Each operation draws
# once: a '#' every 2000
# operations while the tracked
# result length is positive and
# at most 490000000000000 (so
# the length doubles 39
# times and ends near 9 * 10^14,
# huge but under the 10^15
# ceiling), otherwise a letter
# (draw % 10 < 6, the letter
# (draw / 10) % 26), a '*'
# (draw % 10 in 6..7) or a '%'
# (draw % 10 in 8..9), the
# tracked length updated as the
# result would be. Then k is
# four draws folded as
# k = (k * 32768 + draw) %
# 1000000000000000. Generation
# is inside the timed region for
# every implementation. The sink
# folds every answer's character
# code as check = (check * 131 +
# code) % 1000000007 and prints
# "50 cases: checksum N".


def process_str_k(cs, k):
    lens = [0]
    length = 0
    for c in cs:
        if c == '*':
            if length > 0:
                length -= 1
        elif c == '#':
            if length > 500000000000000000:
                length = 1000000000000000000
            else:
                length *= 2
        elif c == '%':
            pass
        elif length < 1000000000000000000:
            length += 1
        lens.append(length)
    if k < 0 or k >= lens[len(cs)]:
        return '.'
    idx = k
    i = len(cs)
    while i > 0:
        i -= 1
        c = cs[i]
        prev = lens[i]
        if c == '*':
            pass
        elif c == '#':
            if idx >= prev:
                idx -= prev
        elif c == '%':
            idx = prev - 1 - idx
        elif idx == prev:
            return c
    return '.'


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    alpha = "abcdefghijklmnopqrstuvwxyz"
    rng = Lcg(3614)
    check = 0
    for _q in range(50):
        s = []
        length = 0
        for i in range(100000):
            r = rng.next()
            if (i % 2000 == 1999
                    and length > 0
                    and length
                    <= 490000000000000):
                s.append('#')
                length *= 2
            elif r % 10 < 6:
                s.append(alpha[(r // 10) % 26])
                length += 1
            elif r % 10 < 8:
                s.append('*')
                if length > 0:
                    length -= 1
            else:
                s.append('%')
        k = 0
        for _j in range(4):
            k = (k * 32768 + rng.next()) \
                % 1000000000000000
        check = (check * 131
                 + ord(process_str_k(s, k))) \
            % 1000000007
    print(f"50 cases: checksum {check}")


if __name__ == "__main__":
    main()
