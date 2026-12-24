#!/usr/bin/env python3
# LeetCode #3512 bench -- Python: the star arm
# (sum(nums) % k) on 2000 random arrays of
# length 1000 (the constraint maximum) with
# values in 1..=1000 from the LCG (seed 3512);
# per case the 1000 values are drawn first and
# then k in 1..=100. Generation is inside the
# timed region. The checksum folds in every
# answer.


def min_operations(nums, k):
    return sum(nums) % k


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3512
    check = 0
    for _case in range(2000):
        nums = []
        for _i in range(1000):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000)
        seed, r = next_random(seed)
        k = 1 + r % 100
        check = (check * 131 + min_operations(nums, k)) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
