#!/usr/bin/env python3
# LeetCode #1966 bench -- Python: the star arm (prefix-max and
# suffix-min arrays) on 100 rounds of 50000-element block-shuffled
# permutations from the LCG: blocks of 16 consecutive values, each
# block Fisher-Yates shuffled within itself, so the value ranges
# increase block by block. A purely shuffled permutation of this
# size almost always has no searchable number at all (the expected
# count is about 2 / n), so the block structure is what keeps the
# per-round count substantial and varying.


def binary_searchable_numbers(nums):
    n = len(nums)
    if n == 0:
        return 0
    prefix_max = [0] * n
    suffix_min = [0] * n
    for i in range(n):
        if i == 0 or nums[i] > prefix_max[i - 1]:
            prefix_max[i] = nums[i]
        else:
            prefix_max[i] = prefix_max[i - 1]
    for i in range(n - 1, -1, -1):
        if i == n - 1 or nums[i] < suffix_min[i + 1]:
            suffix_min[i] = nums[i]
        else:
            suffix_min[i] = suffix_min[i + 1]
    count = 0
    for i in range(n):
        if prefix_max[i] == nums[i] and suffix_min[i] == nums[i]:
            count += 1
    return count


def bench_case(seed, n):
    a = [i - n // 2 for i in range(n)]
    start = 0
    while start < n:
        end = min(start + 16, n)
        for i in range(end - 1, start, -1):
            seed = (seed * 1103515245 + 12345) % 2147483648
            j = start + (seed // 65536) % (i - start + 1)
            a[i], a[j] = a[j], a[i]
        start = end
    return seed, a


def main():
    seed = 1966
    check = 0
    for _ in range(100):
        seed, case = bench_case(seed, 50000)
        got = binary_searchable_numbers(case)
        check = (check * 131 + got) % 1000000007
    print(f"100 rounds of 50000 block-shuffled: checksum {check}")


if __name__ == "__main__":
    main()
