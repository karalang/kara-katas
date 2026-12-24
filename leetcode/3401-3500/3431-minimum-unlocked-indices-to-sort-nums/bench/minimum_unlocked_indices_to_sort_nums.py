#!/usr/bin/env python3
# LeetCode #3431 bench -- Python: the star arm (the
# two gate intervals, endpoints by next(...) over
# enumerate and its reverse) on 200 arrays from the
# LCG, each 25000 values -- 1/2 in the first half,
# 2/3 in the second, so no 3 sits before a 1 and
# every answer is a real count -- with random
# locked bits. The checksum folds in each answer.
# Generation is inside the timed region.


def min_unlocked_indices(nums, locked):
    n = len(nums)
    first2 = next((i for i, x in enumerate(nums) if x == 2), n)
    last1 = next((i for i in range(n - 1, -1, -1) if nums[i] == 1), -1)
    first3 = next((i for i, x in enumerate(nums) if x == 3), n)
    last2 = next((i for i in range(n - 1, -1, -1) if nums[i] == 2), -1)
    if first3 < last1:
        return -1
    return sum(
        1
        for i, s in enumerate(locked)
        if s == 1 and ((first2 <= i < last1) or (first3 <= i < last2))
    )


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3431
    check = 0
    for _q in range(200):
        nums = []
        locked = []
        for i in range(25000):
            seed, r = next_random(seed)
            if i < 12500:
                nums.append(1 + r % 2)
            else:
                nums.append(2 + r % 2)
            seed, r = next_random(seed)
            locked.append(r % 2)
        got = min_unlocked_indices(nums, locked)
        check = (check * 131 + got) % 1000000007
    print(f"200 queries: checksum {check}")


if __name__ == "__main__":
    main()
