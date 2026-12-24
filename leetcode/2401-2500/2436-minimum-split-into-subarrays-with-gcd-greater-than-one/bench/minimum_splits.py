#!/usr/bin/env python3
# LeetCode #2436 bench -- Python: the star arm (greedy, cut
# as late as possible) on 2000 random cases from the LCG:
# 1..1000 elements each, values 2..32769 (the LCG output
# range, capped at 10^9).


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def minimum_splits(nums):
    if not nums:
        return 0
    parts = 1
    g = nums[0]
    if g == 1:
        return -1
    for x in nums[1:]:
        h = gcd(g, x)
        if h == 1:
            if x == 1:
                return -1
            parts += 1
            g = x
        else:
            g = h
    return parts


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2436
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 1000
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(2 + r % 999999999)
        got = minimum_splits(nums)
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
