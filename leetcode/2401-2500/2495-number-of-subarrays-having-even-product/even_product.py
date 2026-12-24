#!/usr/bin/env python3
# LeetCode #2495: Number of Subarrays Having Even Product --
# Python mirror of the star arm: total subarrays minus the
# all-odd ones. A run of L odd values holds L * (L + 1) / 2
# all-odd subarrays; one pass measures the runs, flushing
# each when an even value ends it and once more at the end.


def even_product(nums):
    n = len(nums)
    odd_subarrays = 0
    run = 0
    for x in nums:
        if x % 2 != 0:
            run += 1
        else:
            odd_subarrays += run * (run + 1) // 2
            run = 0
    odd_subarrays += run * (run + 1) // 2
    return n * (n + 1) // 2 - odd_subarrays


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 9
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 12)
    return seed, nums


def main():
    shown = [
        even_product([9,6,7,13]),
        even_product([7,3,5]),
        even_product([2]),
        even_product([1]),
        even_product([2,4,6]),
        even_product([1,3,5,7]),
        even_product([1,2,3]),
        even_product([2,1,1]),
        even_product([1,1,2]),
        even_product([1,1,1,2,1,1]),
        even_product([]),
        even_product([100000]),
        even_product([99999]),
        even_product([100000,99999,99998]),
        even_product([99999,99998]),
        even_product([3,5,2,7,9,4]),
        even_product([2,3,4,5,6,7,8]),
        even_product([1,1,1,1,1,2]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every array of length 0..6 over {1, 2, 3, 4}
    # (base-4 codes) -- 5461 combos
    check = 0
    total = 0
    for n in range(0, 7):
        for code in range(4 ** n):
            nums = []
            rest = code
            for _ in range(n):
                nums.append(1 + rest % 4)
                rest //= 4
            got = even_product(nums)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 5461 combos, {total} subarrays in all, checksum {check}")
    seed = 2495
    check = 0
    total = 0
    for _ in range(2000):
        seed, nums = random_case(seed)
        got = even_product(nums)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} subarrays in all, checksum {check}")


if __name__ == "__main__":
    main()
