#!/usr/bin/env python3
# LeetCode #3396 bench -- Python: the star arm (scan from
# the right with a set of seen values; the first repeat met,
# at index i, gives i / 3 + 1 operations) on 10000 random
# arrays from the LCG: 1000..1500 values in 0..32767, so the
# first repeat from the right turns up after a few hundred
# inserts and most of each array is never scanned. The
# checksum folds in each answer.

def minimum_operations(nums):
    seen = set()
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] in seen:
            return i // 3 + 1
        seen.add(nums[i])
    return 0


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3396
    check = 0
    for _ in range(10000):
        seed, r = next_random(seed)
        n = 1000 + r % 501
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(r)
        check = (check * 131 + minimum_operations(nums)) % 1000000007
    print(f"10000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
