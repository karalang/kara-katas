#!/usr/bin/env python3
# LeetCode #2436: Minimum Split Into Subarrays With GCD
# Greater Than One -- Python mirror of the star arm: greedy,
# cut as late as possible, keeping the current segment's GCD
# and starting a fresh segment exactly when folding in the
# next element would drop it to 1.


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def minimum_splits(nums):
    if not nums:
        return 0
    parts = 1
    g = nums[0]
    if g == 1:
        return -1
    for x in nums[1:]:
        h = gcd(g, x)
        if h == 1:
            if x == 1:
                return -1
            parts += 1
            g = x
        else:
            g = h
    return parts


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
        minimum_splits([12,6,3,14,8]),
        minimum_splits([4,12,6,14]),
        minimum_splits([2]),
        minimum_splits([2,3]),
        minimum_splits([6,10,15]),
        minimum_splits([2,3,5,7]),
        minimum_splits([6,35,10,21]),
        minimum_splits([12,18,20,27]),
        minimum_splits([1]),
        minimum_splits([6,1,6]),
        minimum_splits([]),
        minimum_splits([1000000000]),
        minimum_splits([999999937,2]),
        minimum_splits([1000000000,999999999]),
        minimum_splits([30,42,70,105]),
        minimum_splits([8,12,18,27,36]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every array of length 0..6 over {1, 2, 3, 6}
    # (base-4 codes) -- 5461 combos
    check = 0
    total = 0
    for n in range(0, 7):
        for code in range(4 ** n):
            nums = []
            rest = code
            for _ in range(n):
                nums.append([1, 2, 3, 6][rest % 4])
                rest //= 4
            got = minimum_splits(nums)
            total += got
            check = (check * 131 + got + 2) % 1000000007
    print(f"big sweep: 5461 combos, {total} splits in all, checksum {check}")
    seed = 2436
    check = 0
    total = 0
    for _ in range(2000):
        seed, nums = random_case(seed)
        got = minimum_splits(nums)
        total += got
        check = (check * 131 + got + 2) % 1000000007
    print(f"2000 random cases: {total} splits in all, checksum {check}")


if __name__ == "__main__":
    main()
