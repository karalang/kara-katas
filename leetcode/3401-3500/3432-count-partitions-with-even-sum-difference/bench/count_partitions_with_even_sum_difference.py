#!/usr/bin/env python3
# LeetCode #3432 bench -- Python: the star arm
# (total parity by sum) on 200 arrays from the
# LCG, each 25000 values in 1..100. The checksum
# folds in each answer. Generation is inside the
# timed region.


def count_partitions(nums):
    n = len(nums)
    if n < 2:
        return 0
    return n - 1 if sum(nums) % 2 == 0 else 0


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3432
    check = 0
    for _q in range(200):
        nums = []
        for _i in range(25000):
            seed, r = next_random(seed)
            nums.append(1 + r % 100)
        got = count_partitions(nums)
        check = (check * 131 + got) % 1000000007
    print(f"200 queries: checksum {check}")


if __name__ == "__main__":
    main()
