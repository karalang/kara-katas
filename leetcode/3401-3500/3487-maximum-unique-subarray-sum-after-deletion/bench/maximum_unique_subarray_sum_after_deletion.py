#!/usr/bin/env python3
# LeetCode #3487 bench -- Python: the star arm (one
# pass with a set of the positive values already
# counted, tracking the largest element for the
# no-positive case) on 100 random instances of
# n = 20000 values in -5000..5000 from the LCG (seed
# 3487). The value range is widened past the
# constraints (-100..100) so the set holds thousands
# of distinct positives instead of saturating at 100.
# Generation is inside the timed region. The checksum
# folds in each answer (+ 100, as in the harness).


def max_sum(nums):
    seen = set()
    total = 0
    best = nums[0]
    for x in nums:
        if x > best:
            best = x
        if x > 0 and x not in seen:
            seen.add(x)
            total += x
    if best <= 0:
        return best
    return total


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3487
    check = 0
    for _case in range(100):
        nums = []
        for _i in range(20000):
            seed, r = next_random(seed)
            nums.append(r % 10001 - 5000)
        check = (check * 131 + max_sum(nums) + 100) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()
