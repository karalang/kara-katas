#!/usr/bin/env python3
# LeetCode #2422: Merge Operations to Turn Array Into a
# Palindrome -- Python mirror of the star arm: two pointers
# carrying the sums of the segments being built at each end.
# The smaller end sum can only catch up by absorbing its
# neighbour (one operation); equal sums close a matched pair
# and both pointers step in.


def minimum_operations(nums):
    if not nums:
        return 0
    i, j = 0, len(nums) - 1
    left, right = nums[i], nums[j]
    ops = 0
    while i < j:
        if left == right:
            i += 1
            j -= 1
            if i <= j:
                left, right = nums[i], nums[j]
        elif left < right:
            i += 1
            left += nums[i]
            ops += 1
        else:
            j -= 1
            right += nums[j]
            ops += 1
    return ops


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
        minimum_operations([4, 3, 2, 1, 2, 3, 1]),
        minimum_operations([1, 2, 3, 4]),
        minimum_operations([1, 3, 2, 1, 2, 3, 1]),
        minimum_operations([7]),
        minimum_operations([2, 2]),
        minimum_operations([2, 3]),
        minimum_operations([1, 2, 1]),
        minimum_operations([1, 2, 3, 1]),
        minimum_operations([3, 1, 2]),
        minimum_operations([2, 1, 2, 3]),
        minimum_operations([1, 1, 1, 1]),
        minimum_operations([4, 1, 2]),
        minimum_operations([]),
        minimum_operations([1000000]),
        minimum_operations([1, 1000000]),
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
            got = minimum_operations(nums)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 3280 combos, {total} operations in all, checksum {check}")
    seed = 2422
    check = 0
    total = 0
    for _ in range(2000):
        seed, nums = random_case(seed)
        got = minimum_operations(nums)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} operations in all, checksum {check}")


if __name__ == "__main__":
    main()
