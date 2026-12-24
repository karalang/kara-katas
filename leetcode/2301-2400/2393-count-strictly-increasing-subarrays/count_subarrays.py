#!/usr/bin/env python3
# LeetCode #2393: Count Strictly Increasing Subarrays --
# Python mirror of the star arm: one scan counting subarrays
# by where they end. `run` is the length of the strictly
# increasing run ending at the current element, which is also
# how many strictly increasing subarrays end there; a drop or
# an equal neighbour starts a fresh run of 1.


def count_subarrays(nums):
    total = 0
    run = 0
    prev = None
    for x in nums:
        run = run + 1 if prev is not None and x > prev else 1
        total += run
        prev = x
    return total


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 5)
    return seed, nums


def main():
    shown = [
        count_subarrays([1, 3, 5, 4, 4, 6]),
        count_subarrays([1, 2, 3, 4, 5]),
        count_subarrays([7]),
        count_subarrays([2, 2]),
        count_subarrays([3, 2, 1]),
        count_subarrays([1, 2, 1, 2]),
        count_subarrays([1, 3, 3, 4]),
        count_subarrays([5, 4, 3, 2, 1]),
        count_subarrays([1, 2, 3, 3, 4, 5]),
        count_subarrays([10, 20, 30, 20, 30, 40, 50]),
        count_subarrays([1, 1, 1, 1]),
        count_subarrays([2, 1, 2, 3, 2, 3, 4]),
        count_subarrays([]),
        count_subarrays([1000000]),
        count_subarrays([1, 1000000]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every array of length 0..7 over {1, 2, 3}
    # (base-3 codes) -- 3280 combos
    check = 0
    total = 0
    for n in range(0, 8):
        for code in range(3 ** n):
            nums = []
            rest = code
            for _ in range(n):
                nums.append(1 + rest % 3)
                rest //= 3
            got = count_subarrays(nums)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 3280 combos, {total} subarrays in all, checksum {check}")
    seed = 2393
    check = 0
    total = 0
    for _ in range(2000):
        seed, nums = random_case(seed)
        got = count_subarrays(nums)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} subarrays in all, checksum {check}")


if __name__ == "__main__":
    main()
