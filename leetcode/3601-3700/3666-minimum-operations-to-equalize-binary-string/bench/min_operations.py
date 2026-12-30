#!/usr/bin/env python3
# Bench for LeetCode #3666: the star
# arm on 200 cases generated in the
# loop. Each case is a binary string
# of n = 20000 characters drawn from
# the LCG seeded 3666 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536 --
# continuing across cases. The first
# draw of a case sets k = 1 + draw %
# 10; each character is then '0' on
# an even draw and '1' on an odd one,
# so about half the string is zeros
# and the small k makes the answer
# large when it exists at all: 146 of
# the 200 cases answer between 1 and
# 10154 operations and 54 are
# impossible, scanning the whole
# i loop to n. Every case counts all
# 20000 characters before the
# parity-and-capacity loop, so no
# case exits early. The work is the
# zero count and the i loop, on top
# of the same generation loop every
# implementation runs. Generation is
# inside the timed region for every
# implementation. The sink folds
# every answer as check = (check *
# 131 + answer + 2) % 1000000007 and
# prints "200 cases: checksum N".



def min_operations(s, k):
    n = len(s)
    z = s.count("0")
    if z == 0:
        return 0
    if k <= 0 or k > n:
        return -1
    for i in range(1, n + 1):
        if (i * k - z) % 2 != 0:
            continue
        cap_zero = i if i % 2 == 1 else i - 1
        cap_one = i if i % 2 == 0 else i - 1
        lo = max(z, i * k - (n - z) * cap_one)
        hi = min(z * cap_zero, i * k)
        if (lo - z) % 2 != 0:
            lo += 1
        if lo <= hi:
            return i
    return -1


def main():
    state = 3666
    check = 0
    for _case in range(200):
        state = (state * 1103515245
                 + 12345) % 2147483648
        k = 1 + (state // 65536) % 10
        chars = []
        for _j in range(20000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            chars.append(
                "0" if (state // 65536) % 2 == 0
                else "1")
        ans = min_operations("".join(chars), k)
        check = (check * 131 + ans + 2) \
            % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
