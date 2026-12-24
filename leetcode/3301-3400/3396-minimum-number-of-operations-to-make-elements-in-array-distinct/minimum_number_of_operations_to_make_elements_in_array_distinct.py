#!/usr/bin/env python3
# LeetCode #3396: Minimum Number of Operations to Make
# Elements in Array Distinct -- Python mirror of the star
# arm: scan from the right with a set of the values already
# seen. The first repeat met from the right, at index i, is
# the rightmost index whose value repeats later, so the
# surviving suffix must start after it: i // 3 + 1
# operations. No repeat means already distinct: 0.


def minimum_operations(nums):
    seen = set()
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] in seen:
            return i // 3 + 1
        seen.add(nums[i])
    return 0


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_nums(seed, n, m):
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % m)
    return seed, nums


def main():
    shown = [
        minimum_operations([1, 2, 3, 4, 2, 3, 3, 5, 7]),
        minimum_operations([4, 5, 6, 4, 4]),
        minimum_operations([6, 7, 8, 9]),
        minimum_operations([]),
        minimum_operations([1]),
        minimum_operations([1, 1]),
        minimum_operations([1, 1, 1]),
        minimum_operations([1, 1, 1, 1]),
        minimum_operations([1, 2, 1]),
        minimum_operations([1, 2, 3, 1]),
        minimum_operations([1, 2, 3, 4, 1]),
        minimum_operations([1, 2, 3, 3, 3]),
        minimum_operations([5, 5, 5, 5, 5]),
        minimum_operations([1, 2, 3, 4, 5, 6, 1]),
        minimum_operations([3, 1, 2, 3]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 1..=100 repeated 10 times (1000 values);
    # the last 100 are distinct and the value before them
    # repeats the last one, at index 899, so 899 // 3 + 1
    # = 300.
    big = [i % 100 + 1 for i in range(1000)]
    print(f"big case: {minimum_operations(big)}")
    # 2000 random cases: 1..100 values drawn from 1..=m for
    # m in 1..20.
    seed = 3396
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 100
        seed, r = next_random(seed)
        m = 1 + r % 20
        seed, nums = random_nums(seed, n, m)
        check = fold_check(check, minimum_operations(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
