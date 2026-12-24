#!/usr/bin/env python3
# LeetCode #3205 bench -- Python: the star arm (suffix-maximum
# greedy: one right-to-left pass accumulating the running
# maximum of nums[1..]) on 10000 random arrays from the LCG:
# 800..1200 values in 1..100000. The checksum folds in each
# array's score. Generation is inside the timed region, as in
# every mirror.


def maximum_array_hopping_score_i(nums):
    best = 0
    total = 0
    for i in range(len(nums) - 1, 0, -1):
        if nums[i] > best:
            best = nums[i]
        total += best
    return total


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3205
    check = 0
    for _ in range(10000):
        seed, r = next_random(seed)
        n = 800 + r % 401
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 100000)
        check = (check * 131 + maximum_array_hopping_score_i(nums)) % 1000000007
    print(f"10000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
