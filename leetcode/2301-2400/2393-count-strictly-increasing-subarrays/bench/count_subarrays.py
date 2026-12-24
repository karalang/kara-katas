#!/usr/bin/env python3
# LeetCode #2393 bench -- Python: the star arm (ending-run
# scan) on 2000 random cases from the LCG: 1..1000 elements
# each, values 1..32768 (the LCG output range, capped at 10^6).


def count_subarrays(nums):
    total = 0
    run = 0
    prev = None
    for x in nums:
        run = run + 1 if prev is not None and x > prev else 1
        total += run
        prev = x
    return total


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2393
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 1000
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000000)
        got = count_subarrays(nums)
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
