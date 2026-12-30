#!/usr/bin/env python3
# Bench for LeetCode #3675: the star arm on 120
# cases generated in the loop. Each case is a
# string of n = 25000 lowercase letters drawn from
# the LCG seeded 3675 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw = state /
# 65536 -- continuing across cases. The first draw
# of a case sets a base letter, draw % 23, and each
# letter is then base + draw % 4, so a case uses a
# four-letter window of the alphabet and its
# answer, set by the smallest non-'a' letter
# present, varies from case to case (4 to 25 over
# these 120 cases) instead of saturating at 25 as a
# full-alphabet string of this length would. Every
# case scans all 25000 letters taking the maximum
# distance to 'a', so no case exits early.
# Generation is inside the timed region for every
# implementation. The sink folds each answer as
# check = (check * 131 + ans) % 1000000007 and
# prints "120 cases: checksum N".


def min_operations(s):
    return max(
        ((26 - (ord(c) - 97)) % 26
         for c in s if 'a' <= c <= 'z'),
        default=0)


def main():
    state = 3675
    check = 0
    for _case in range(120):
        state = (state * 1103515245
                 + 12345) % 2147483648
        base = (state // 65536) % 23
        cs = []
        for _i in range(25000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            cs.append(chr(97 + base
                          + (state // 65536) % 4))
        ans = min_operations("".join(cs))
        check = (check * 131 + ans) \
            % 1000000007
    print(f"120 cases: checksum {check}")


if __name__ == "__main__":
    main()
