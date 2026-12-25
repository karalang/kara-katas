#!/usr/bin/env python3
# LeetCode #3595: Once Twice -- Python
# mirror of the star arm. On 32-bit patterns
# the two-mask modulo-3 automaton (ones =
# bits at count 1 mod 3, twos = bits at 2
# mod 3) leaves, after thrice values cancel,
# the bits where the once value a and twice
# value b differ: ones marks bits only a
# has, twos bits only b has. Splitting the
# array on the lowest differing bit puts a
# and b on opposite sides with every thrice
# value intact on one side, and the same
# automaton per side recovers that side's
# exceptional value as ones | twos. The
# output is byte-identical to the Kara arms.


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


def fold_pair(check, got):
    check = (check * 131 + 3) % 1000000007
    for value in got:
        check = (check * 131
                 + (value & 4294967295)
                 % 1000000007) % 1000000007
    return check


def show(got):
    return "[" + ",".join(str(x) for x in got) + "]"


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    groups = 1 + rng.next() % 8
    start = (rng.next() % 2001 - 1000) * 1000003
    step = (1 + rng.next() % 997) * 7919
    nums = [start, start + step, start + step]
    for i in range(groups):
        value = start + (i + 2) * step
        nums.extend([value, value, value])
    i = len(nums) - 1
    while i > 0:
        j = rng.next() % (i + 1)
        nums[i], nums[j] = nums[j], nums[i]
        i -= 1
    return nums


def main():
    cases = [
        [2, 2, 3, 2, 5, 5, 5, 7, 7],
        [4, 4, 6, 4, 9, 9, 9, 6, 8],
        [5, 7, 7],
        [0, 0, 1],
        [-1, -1, -2],
        [-2147483648, 2147483647, 2147483647],
        [2147483647, -2147483648, -2147483648],
        [-5, -9, -1, -9, -1, -1],
        [0, -2147483648, 123, -2147483648,
         123, 123],
        [8, 9, 100, 9, 100, 100],
        [1073741823, 1073741822, -7,
         1073741822, -7, -7],
        [42, -42, -42, 1000000, 1000000,
         1000000, -1000000, -1000000,
         -1000000],
        [1, 2, -2147483648, 2, 2147483647,
         -2147483648, 2147483647,
         -2147483648, 2147483647],
        [-2147483647, 2147483646, 0,
         2147483646, 0, 0],
        [-100, 1, 100, 2, 3, 100, 1, 2, 3, 1,
         2, 3],
        [3, 3, 3, -3, -3, 0],
    ]
    print(" ".join(show(once_twice(c))
                   for c in cases))
    big = 0
    for a in range(-4, 5):
        for b in range(-4, 5):
            for t in range(-4, 5):
                if a != b and t != a and t != b:
                    big = fold_pair(
                        big,
                        once_twice([t, a, b, t, b, t]))
    print(f"big case: checksum {big}")
    rng = Lcg(3595)
    check = 0
    for _ in range(1000):
        check = fold_pair(
            check, once_twice(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
