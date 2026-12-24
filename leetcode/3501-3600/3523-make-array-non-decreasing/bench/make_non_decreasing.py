#!/usr/bin/env python3
# LeetCode #3523 bench -- Python: the
# star arm (one pass carrying the running
# maximum, counting prefix records) on
# 100 arrays of length 200000 (the
# constraint maximum) with values in
# 1..=200000 from the LCG (seed 3523).
# Generation is inside the timed region.
# The checksum folds in each array's
# answer.


def make_non_decreasing(nums):
    best = 0
    count = 0
    for x in nums:
        if x >= best:
            best = x
            count += 1
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3523
    check = 0
    for _case in range(100):
        nums = []
        for _i in range(200000):
            seed, r = next_random(seed)
            nums.append(1 + r % 200000)
        check = (check * 131
                 + make_non_decreasing(nums)) % 1000000007
    print(f"100 arrays: checksum {check}")


if __name__ == "__main__":
    main()
