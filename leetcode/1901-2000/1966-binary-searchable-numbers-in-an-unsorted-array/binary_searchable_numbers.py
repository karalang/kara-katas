#!/usr/bin/env python3
# LeetCode #1966: Binary Searchable Numbers in an Unsorted Array --
# Python mirror of the star arm: prefix-max and suffix-min arrays; a
# value is searchable iff it equals both.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def shuffled(seed, n):
    a = [i - n // 2 for i in range(n)]
    for i in range(n - 1, 0, -1):
        seed, r = next_random(seed)
        j = r % (i + 1)
        a[i], a[j] = a[j], a[i]
    return seed, a


def big_case(seed, n):
    a = [i - n // 2 for i in range(n)]
    start = 0
    while start < n:
        end = min(start + 16, n)
        for i in range(end - 1, start, -1):
            seed, r = next_random(seed)
            j = start + r % (i - start + 1)
            a[i], a[j] = a[j], a[i]
        start = end
    return seed, a


def random_case(seed, max_n):
    seed, r = next_random(seed)
    return shuffled(seed, 1 + r % max_n)


def main():
    shown = [
        binary_searchable_numbers([7]),
        binary_searchable_numbers([-1, 5, 2]),
        binary_searchable_numbers([1, 2, 3, 4, 5]),
        binary_searchable_numbers([5, 4, 3, 2, 1]),
        binary_searchable_numbers([1, 3, 2]),
        binary_searchable_numbers([2, 1]),
        binary_searchable_numbers([1, 2]),
        binary_searchable_numbers([3, 1, 2]),
        binary_searchable_numbers([2, 3, 1]),
        binary_searchable_numbers([-5, -1, 0, 10]),
        binary_searchable_numbers([10, -5, 0]),
        binary_searchable_numbers([1, 4, 2, 3]),
    ]
    print(" ".join(str(v) for v in shown))
    seed = 1966
    seed, big = big_case(seed, 100000)
    print(f"big array: {len(big)} elements, {binary_searchable_numbers(big)} searchable")
    check = 0
    total = 0
    for _ in range(2000):
        seed, case = random_case(seed, 12)
        got = binary_searchable_numbers(case)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} searchable, checksum {check}")


if __name__ == "__main__":
    main()
