#!/usr/bin/env python3
# Bench for LeetCode #3658: the star
# arm on 5000000 random n in 1..=1000
# from the LCG seeded 3658 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536, n
# = 1 + draw % 1000 -- continuing
# across cases, so n varies over the
# whole constraint range and no
# implementation can specialize the
# gcd to a constant. Each case forms
# the closed forms n * n and n * (n +
# 1) and takes their gcd; the work is
# the generation step, the two
# products, the gcd, and the sink
# fold, the same for every
# implementation. Generation is inside
# the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 +
# ans) % 1000000007 and prints
# "5000000 cases: checksum N". Python
# takes the gcd with math.gcd, the
# mirror of Kara's i64.gcd.

import math


def gcd_of_odd_even_sums(n):
    if n < 1:
        return -1
    return math.gcd(n * n, n * (n + 1))


def main():
    state = 3658
    check = 0
    for _case in range(5000000):
        state = (state * 1103515245
                 + 12345) % 2147483648
        n = 1 + (state // 65536) % 1000
        ans = gcd_of_odd_even_sums(n)
        check = (check * 131 + ans) \
            % 1000000007
    print(f"5000000 cases: checksum {check}")


if __name__ == "__main__":
    main()
