#!/usr/bin/env python3
# LeetCode #2495 bench -- Python: the star arm (total
# subarrays minus the all-odd runs) on 100 random cases from
# the LCG: 1..32768 elements each, values 1..32768 (the LCG
# output range, shifted by one).


def even_product(nums):
    n = len(nums)
    odd_subarrays = 0
    run = 0
    for x in nums:
        if x % 2 != 0:
            run += 1
        else:
            odd_subarrays += run * (run + 1) // 2
            run = 0
    odd_subarrays += run * (run + 1) // 2
    return n * (n + 1) // 2 - odd_subarrays


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2495
    check = 0
    for _ in range(100):
        seed, r = next_random(seed)
        n = 1 + r % 32768
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r)
        got = even_product(nums)
        check = (check * 131 + got) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()
