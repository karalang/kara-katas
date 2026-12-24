#!/usr/bin/env python3
# LeetCode #3452 bench -- Python: the star arm (mark the losers
# of each distance-k pair with one zip pass over the shifted
# slices, then sum the unmarked) on 2000 random arrays from the
# LCG: 8000..12000 values in 0..999, k in 1..floor(n / 2). The
# checksum folds in each case's answer.


def sum_of_good_numbers(nums, k):
    n = len(nums)
    if k >= n:
        return sum(nums)
    bad = [False] * n
    for i, (a, b) in enumerate(zip(nums[:n - k], nums[k:])):
        if a <= b:
            bad[i] = True
        if b <= a:
            bad[i + k] = True
    total = 0
    for v, is_bad in zip(nums, bad):
        if not is_bad:
            total += v
    return total


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3452
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 8000 + r % 4001
        seed, r = next_random(seed)
        k = 1 + r % (n // 2)
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(r % 1000)
        check = (check * 131 + sum_of_good_numbers(nums, k)) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
