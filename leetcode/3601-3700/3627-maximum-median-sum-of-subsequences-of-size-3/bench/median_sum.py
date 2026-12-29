#!/usr/bin/env python3
# Bench for LeetCode #3627: the star arm
# on 20 queries, each 300000 values
# generated in the loop from the LCG
# seeded 3627 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw
# = state / 65536 -- continuing across
# queries. Each value is 1 + (draw *
# 1000003) % 1000000000, one draw per
# value, spreading values over 1..10^9.
# Generation is inside the timed region
# for every implementation. The sink
# folds every answer as check = (check *
# 131 + got) % 1000000007 and prints "20
# cases: checksum N".


def median_sum(nums):
    if len(nums) % 3 != 0:
        return 0
    ordered = sorted(nums)
    return sum(ordered[len(nums) // 3::2])


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3627)
    check = 0
    for _q in range(20):
        nums = []
        for _i in range(300000):
            r = rng.next()
            nums.append(1 + (r * 1000003)
                        % 1000000000)
        check = (check * 131
                 + median_sum(nums)) \
            % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
