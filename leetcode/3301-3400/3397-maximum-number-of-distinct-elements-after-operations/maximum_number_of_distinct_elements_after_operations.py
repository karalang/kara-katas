#!/usr/bin/env python3
# LeetCode #3397: Maximum Number of Distinct Elements
# After Operations -- Python mirror of the star arm: sort,
# then assign each element the smallest value still free in
# its interval [v - k, v + k], i.e. max(v - k, prev + 1);
# skip the element when that exceeds v + k.


def max_distinct_elements(nums, k):
    prev = None
    count = 0
    for v in sorted(nums):
        lo = v - k if prev is None else max(v - k, prev + 1)
        if lo <= v + k:
            count += 1
            prev = lo
    return count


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
        max_distinct_elements([1, 2, 2, 3, 3, 4], 2),
        max_distinct_elements([4, 4, 4, 4], 1),
        max_distinct_elements([], 0),
        max_distinct_elements([1], 0),
        max_distinct_elements([5], 1000000000),
        max_distinct_elements([1, 1], 0),
        max_distinct_elements([1, 1], 1),
        max_distinct_elements([1, 1, 1], 1),
        max_distinct_elements([1, 1, 1, 1], 1),
        max_distinct_elements([10, 10, 10], 0),
        max_distinct_elements([3, 1, 2], 0),
        max_distinct_elements([1000000000, 1000000000], 1000000000),
        max_distinct_elements([1, 1000000000], 0),
        max_distinct_elements([2, 2, 2, 2, 2], 2),
        max_distinct_elements([7, 7, 7, 7, 7, 7, 7], 2),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 1..=50 repeated 20 times (1000 values)
    # with k = 2; every integer from -1 to 52 is within 2 of
    # some element, so all 54 of them can be taken.
    big = [i % 50 + 1 for i in range(1000)]
    print(f"big case: {max_distinct_elements(big, 2)}")
    # 2000 random cases: 1..12 values drawn from 1..=m for
    # m in 1..8, with k in 0..3.
    seed = 3397
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        m = 1 + r % 8
        seed, r = next_random(seed)
        k = r % 4
        seed, nums = random_nums(seed, n, m)
        check = fold_check(check, max_distinct_elements(nums, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
