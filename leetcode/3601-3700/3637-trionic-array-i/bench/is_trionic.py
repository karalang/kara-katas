#!/usr/bin/env python3
# Bench for LeetCode #3637: the star
# arm on 20000 queries, each at the
# constraint ceiling of n = 100,
# generated in the loop from the LCG
# seeded 3637 -- state = (state *
# 1103515245 + 12345) % 2147483648,
# draw = state / 65536 -- continuing
# across queries. Each query draws a
# kind, then the first and middle
# segment lengths a and b, each
# uniform in 20..39 steps (the last
# segment takes the remaining
# 99 - a - b steps), then one step
# size uniform in 1..3 per step,
# walking up from -300, then down,
# then up. Kind 0 is trionic as
# built; kind 1 flips the very last
# step down, so the array rises,
# falls, rises and falls once at the
# end and is not trionic, while the
# scan still walks the whole array
# either way. Values stay within
# -400..0, inside the -1000..1000
# constraint range. Generation is
# inside the timed region for every
# implementation. The sink folds
# every answer bit as check =
# (check * 131 + bit) % 1000000007
# and prints "20000 cases: checksum
# N".
#


def is_trionic(nums):
    n = len(nums)
    if n < 4:
        return False
    i = 0
    while i + 1 < n and nums[i] < nums[i + 1]:
        i += 1
    if i == 0:
        return False
    p = i
    while i + 1 < n and nums[i] > nums[i + 1]:
        i += 1
    if i == p or i == n - 1:
        return False
    while i + 1 < n and nums[i] < nums[i + 1]:
        i += 1
    return i == n - 1


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3637)
    check = 0
    for _q in range(20000):
        kind = rng.next() % 2
        a = 20 + rng.next() % 20
        b = 20 + rng.next() % 20
        c = 99 - a - b
        cur = -300
        nums = [cur]
        for _i in range(a):
            cur += 1 + rng.next() % 3
            nums.append(cur)
        for _i in range(b):
            cur -= 1 + rng.next() % 3
            nums.append(cur)
        for i in range(c):
            step = 1 + rng.next() % 3
            if kind == 1 and i == c - 1:
                cur -= step
            else:
                cur += step
            nums.append(cur)
        got = 1 if is_trionic(nums) else 0
        check = (check * 131 + got) % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
