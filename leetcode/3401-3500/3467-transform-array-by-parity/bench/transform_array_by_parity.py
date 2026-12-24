#!/usr/bin/env python3
# LeetCode #3467 bench -- Python: the star arm (count
# the evens, then that many 0s followed by 1s) on 100
# random arrays of n = 100000 from the LCG, values in
# 1..1000 -- scaled far beyond the n <= 100 constraint
# so the work is measurable. The checksum folds in each
# output element.


def transform_array(nums):
    evens = sum(1 for x in nums if x % 2 == 0)
    return [0] * evens + [1] * (len(nums) - evens)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3467
    check = 0
    for _case in range(100):
        nums = []
        for _i in range(100000):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000)
        for v in transform_array(nums):
            check = (check * 131 + v) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()
