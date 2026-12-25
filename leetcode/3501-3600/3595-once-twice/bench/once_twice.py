#!/usr/bin/env python3
# Bench for LeetCode #3595: the star arm on
# 200 cases of n = 30000, generated in the
# loop: for case c the once value is
# -1500000000 + c, the twice value is
# 1500000000 - c, and 9999 thrice values
# i * 100003 - 500000000 + 17 * c for i in
# 0..9999 (a range disjoint from both
# exceptional values) are interleaved by
# thirds -- value(i), value(i + 3333 mod
# 9999), value(i + 6666 mod 9999) -- so the
# three copies of each thrice value sit a
# third of the array apart. Generation is
# inside the timed region for every
# implementation. The sink folds every
# answer pair as check = (check * 131 + 3)
# % 1000000007 and then, per value, check =
# (check * 131 + (value & 4294967295) %
# 1000000007) % 1000000007, and prints
# "200 cases: checksum N".


def to_signed32(pattern):
    if pattern >= 2147483648:
        return pattern - 4294967296
    return pattern


def once_twice(nums):
    ones = 0
    twos = 0
    for x in nums:
        u = x & 4294967295
        new_ones = (ones ^ u) & ~twos
        twos = (twos ^ u) & ~new_ones
        ones = new_ones
    diff = ones | twos
    if diff == 0:
        return [0, 0]
    bit = 1
    while (diff & bit) == 0:
        bit <<= 1
    a_in_one = (ones & bit) != 0
    ones0 = twos0 = ones1 = twos1 = 0
    for x in nums:
        u = x & 4294967295
        if (u & bit) != 0:
            new_ones = (ones1 ^ u) & ~twos1
            twos1 = (twos1 ^ u) & ~new_ones
            ones1 = new_ones
        else:
            new_ones = (ones0 ^ u) & ~twos0
            twos0 = (twos0 ^ u) & ~new_ones
            ones0 = new_ones
    part0 = to_signed32(ones0 | twos0)
    part1 = to_signed32(ones1 | twos1)
    if a_in_one:
        return [part1, part0]
    return [part0, part1]


def value(i, c):
    return i * 100003 - 500000000 + 17 * c


def main():
    check = 0
    for c in range(200):
        nums = [-1500000000 + c,
                1500000000 - c,
                1500000000 - c]
        for i in range(9999):
            nums.append(value(i, c))
            nums.append(value((i + 3333) % 9999, c))
            nums.append(value((i + 6666) % 9999, c))
        got = once_twice(nums)
        check = (check * 131 + 3) % 1000000007
        for v in got:
            check = (check * 131
                     + (v & 4294967295)
                     % 1000000007) % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
