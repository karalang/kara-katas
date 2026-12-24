#!/usr/bin/env python3
# LeetCode #3397 bench -- Python: the star arm (sort, then assign each
# element the smallest free value in [v - k, v + k]) on
# 200 random arrays from the LCG: 20000 values in
# 0..32767 with k in 0..20 drawn per case. The checksum
# folds in each answer.

def max_distinct_elements(nums, k):
    prev = None
    count = 0
    for v in sorted(nums):
        lo = v - k if prev is None else max(v - k, prev + 1)
        if lo <= v + k:
            count += 1
            prev = lo
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3397
    check = 0
    for _ in range(200):
        seed, r = next_random(seed)
        k = r % 21
        nums = []
        for _v in range(20000):
            seed, r = next_random(seed)
            nums.append(r % 32768)
        check = (check * 131 + max_distinct_elements(nums, k)) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
