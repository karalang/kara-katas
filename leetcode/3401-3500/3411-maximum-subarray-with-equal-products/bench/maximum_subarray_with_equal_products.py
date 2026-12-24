#!/usr/bin/env python3
# LeetCode #3411 bench -- Python: the star arm
# (sliding window over pairwise-coprime subarrays,
# prime-factor counts for 2, 3, 5, 7, answer floored
# at min(n, 2)) on 400 queries from the LCG, each of
# length 10000 with values in 1..10. The checksum
# folds in each answer.


def max_length(nums):
    n = len(nums)
    counts = [0] * 8
    bad = 0
    left = 0
    ans = 0
    for right in range(n):
        for p in (2, 3, 5, 7):
            if nums[right] % p == 0:
                counts[p] += 1
                if counts[p] == 2:
                    bad += 1
        while bad > 0:
            for p in (2, 3, 5, 7):
                if nums[left] % p == 0:
                    if counts[p] == 2:
                        bad -= 1
                    counts[p] -= 1
            left += 1
        if right - left + 1 > ans:
            ans = right - left + 1
    return max(ans, min(n, 2))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3411
    check = 0
    for _ in range(400):
        nums = []
        for _i in range(10000):
            seed, r = next_random(seed)
            nums.append(1 + r % 10)
        check = (check * 131 + max_length(nums)) % 1000000007
    print(f"400 queries: checksum {check}")


if __name__ == "__main__":
    main()
