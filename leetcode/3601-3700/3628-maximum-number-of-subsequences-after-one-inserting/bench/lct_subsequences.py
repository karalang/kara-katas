#!/usr/bin/env python3
# Bench for LeetCode #3628: the star arm
# on 20 queries, each a 100000-character
# uppercase string (the constraint
# ceiling) generated in the loop from
# the LCG seeded 3628 -- state = (state
# * 1103515245 + 12345) % 2147483648,
# draw = state / 65536 -- continuing
# across queries. Each character is 'A'
# + draw % 26, one draw per character,
# so about a twenty-sixth of the string
# is each of 'L', 'C' and 'T' and the
# answers run near 10^10, past the
# checksum modulus. Generation is inside
# the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + got %
# 1000000007) % 1000000007, reducing got
# first, and prints "20 cases: checksum
# N".
#


def lct_subsequences(s):
    r = 0
    for c in s:
        if c == "T":
            r += 1
    l = 0
    lc = 0
    ct = 0
    lct = 0
    best_c = 0
    for c in s:
        if l * r > best_c:
            best_c = l * r
        if c == "L":
            l += 1
        elif c == "C":
            lc += l
            ct += r
        elif c == "T":
            lct += lc
            r -= 1
    if l * r > best_c:
        best_c = l * r
    gain = ct
    if lc > gain:
        gain = lc
    if best_c > gain:
        gain = best_c
    return lct + gain


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3628)
    check = 0
    for _q in range(20):
        cs = []
        for _i in range(100000):
            cs.append(chr(65 + rng.next() % 26))
        s = "".join(cs)
        check = (check * 131
                 + lct_subsequences(s)
                 % 1000000007) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
