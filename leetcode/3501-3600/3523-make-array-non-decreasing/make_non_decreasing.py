#!/usr/bin/env python3
# LeetCode #3523: Make Array
# Non-decreasing -- Python mirror of the
# star arm: one fold carrying the running
# maximum. Every segment of a valid
# partition owns a distinct prefix-record
# position (its maximum element is at
# least everything before it), and
# cutting just after each record achieves
# that bound, so the answer is exactly
# the number of elements at least the
# maximum of all elements before them.


def make_non_decreasing(nums):
    best = 0
    count = 0
    for x in nums:
        if x >= best:
            best = x
            count += 1
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 5)
    return seed, nums


def big_case():
    seed = 1234567
    nums = []
    for _i in range(20):
        seed, r = next_random(seed)
        nums.append(1 + r % 20)
    return nums


def main():
    cases = [
        [4, 2, 5, 3, 5],
        [1, 2, 3],
        [1],
        [5, 4, 3, 2, 1],
        [3, 3, 3],
        [2, 1, 2],
        [2, 3, 1, 3],
        [10, 1, 2, 3],
        [1, 3, 2, 3, 2, 4],
        [5, 1, 4, 2, 3],
        [1, 2, 2, 1, 2],
        [200000, 1, 200000],
        [],
        [7, 7, 6, 7, 6, 7],
    ]
    shown = [str(make_non_decreasing(nums))
             for nums in cases]
    print(" ".join(shown))
    print(f"big case: checksum "
          f"{(0 * 131 + make_non_decreasing(big_case())) % 1000000007}")
    # 1000 random cases from the LCG (seed
    # 3523), generated as in random_case.
    seed = 3523
    check = 0
    for _case in range(1000):
        seed, nums = random_case(seed)
        check = (check * 131
                 + make_non_decreasing(nums)) % 1000000007
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
