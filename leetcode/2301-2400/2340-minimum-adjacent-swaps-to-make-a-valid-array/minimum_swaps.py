#!/usr/bin/env python3
# LeetCode #2340: Minimum Adjacent Swaps to Make a Valid Array --
# Python mirror of the star arm: one pass for the first occurrence
# of the minimum (strict <) and the last occurrence of the
# maximum (>=). Bubbling the minimum to the front costs first_min
# swaps and the maximum to the back n - 1 - last_max, minus one
# when the two journeys cross.


def minimum_swaps(nums):
    if not nums:
        return 0
    lo = hi = nums[0]
    first_min = last_max = 0
    for i in range(1, len(nums)):
        if nums[i] < lo:
            lo = nums[i]
            first_min = i
        if nums[i] >= hi:
            hi = nums[i]
            last_max = i
    ans = first_min + (len(nums) - 1 - last_max)
    if first_min > last_max:
        ans -= 1
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        minimum_swaps([3, 4, 5, 5, 3, 1]),
        minimum_swaps([9]),
        minimum_swaps([1, 2, 3]),
        minimum_swaps([3, 2, 1]),
        minimum_swaps([2, 1]),
        minimum_swaps([1, 3, 2]),
        minimum_swaps([2, 3, 1]),
        minimum_swaps([5, 5, 5]),
        minimum_swaps([5, 1, 5]),
        minimum_swaps([5, 5, 1]),
        minimum_swaps([2, 2, 1, 3, 3]),
        minimum_swaps([3, 1, 3, 1]),
        minimum_swaps([4, 4, 1, 4]),
        minimum_swaps([]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every array of length 1..6 over {1, 2, 3},
    # enumerated in base 3 -- 1092 combos
    check = 0
    total = 0
    for n in range(1, 7):
        for code in range(3 ** n):
            nums = []
            rest = code
            for _ in range(n):
                nums.append(rest % 3 + 1)
                rest //= 3
            got = minimum_swaps(nums)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 1092 combos, {total} swaps in all, checksum {check}")
    seed = 2340
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 8
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 4)
        got = minimum_swaps(nums)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} swaps in all, checksum {check}")


if __name__ == "__main__":
    main()
