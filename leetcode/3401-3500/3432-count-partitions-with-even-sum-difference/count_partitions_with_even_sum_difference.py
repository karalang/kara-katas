#!/usr/bin/env python3
# LeetCode #3432: Count Partitions with Even Sum
# Difference -- Python mirror of the star arm:
# left - right = 2 * left - total, so a split is
# even exactly when the total is even, and the
# answer is n - 1 or 0 by the total's parity.


def count_partitions(nums):
    n = len(nums)
    if n < 2:
        return 0
    return n - 1 if sum(nums) % 2 == 0 else 0


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        count_partitions([10, 10, 3, 7, 6]),
        count_partitions([1, 2, 2]),
        count_partitions([1, 2, 3, 4]),
        count_partitions([]),
        count_partitions([5]),
        count_partitions([2, 2]),
        count_partitions([1, 1]),
        count_partitions([1, 2]),
        count_partitions([100, 100]),
        count_partitions([1, 100]),
        count_partitions([3, 3, 3]),
        count_partitions([2, 4, 6, 8]),
        count_partitions([1, 3, 5]),
        count_partitions([7, 7, 7, 7]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: [10, 10, 3, 7, 6] repeated 2000
    # times, 10000 values with an even total.
    pattern = [10, 10, 3, 7, 6]
    big = [pattern[i % 5] for i in range(10000)]
    print(f"big case: {count_partitions(big)}")
    # 2000 random cases: n in 2..12, values 1..100.
    seed = 3432
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 11
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 100)
        check = fold_check(check, count_partitions(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
