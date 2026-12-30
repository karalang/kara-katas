#!/usr/bin/env python3
# Bench for LeetCode #3662: the star arm
# on 120 cases generated in the loop.
# Each case is a string of n = 25000
# lowercase letters drawn from the LCG
# seeded 3662 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw
# = state / 65536 -- continuing across
# cases. The first draw of a case sets k
# to 950 or 1000 by its parity; each
# letter is then 'a' + draw % 26, so
# each of the 26 letters occurs about
# 962 times and roughly half of them
# fall below either threshold: kept
# results run from 4645 to all 25000
# characters, about 15676 on average,
# and every case counts all 25000
# letters and builds its result, so no
# case exits early. The work is the two
# passes over the string -- counting
# into the 26-slot table, then filtering
# into the output -- on top of the same
# generation loop every implementation
# runs. Generation is inside the timed
# region for every implementation. The
# sink folds each result as fold(check,
# result length) then fold(check, char
# code) per character, where fold(check,
# v) = (check * 131 + v) % 1000000007,
# and prints "120 cases: checksum N".


def filter_characters(s, k):
    if k <= 1:
        return ""
    counts = [0] * 26
    other = {}
    for c in s:
        idx = ord(c) - 97
        if 0 <= idx < 26:
            counts[idx] += 1
        else:
            other[c] = other.get(c, 0) + 1
    out = []
    for c in s:
        idx = ord(c) - 97
        copies = counts[idx] \
            if 0 <= idx < 26 \
            else other.get(c, 0)
        if copies < k:
            out.append(c)
    return "".join(out)


def main():
    state = 3662
    check = 0
    for _case in range(120):
        state = (state * 1103515245
                 + 12345) % 2147483648
        k = 950 if (state // 65536) % 2 == 0 \
            else 1000
        cs = []
        for _i in range(25000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            cs.append(chr(97 + (state // 65536)
                          % 26))
        ans = filter_characters(
            "".join(cs), k)
        check = (check * 131 + len(ans)) \
            % 1000000007
        for c in ans:
            check = (check * 131 + ord(c)) \
                % 1000000007
    print(f"120 cases: checksum {check}")


if __name__ == "__main__":
    main()
