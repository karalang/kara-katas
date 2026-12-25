#!/usr/bin/env python3
# Bench for LeetCode #3576: the star arm on
# 30 cases of n = 100000 with k = 50000,
# generated in the loop from the LCG (seed
# 3576, continuing across cases): each value
# is 1 - 2 * (draw % 2), so 1 or -1 with
# equal chance, and the budget sits at the
# mean forced-flip count, so about half the
# cases answer true. Generation is inside
# the timed region for every implementation.
# The sink folds every answer as a bit, got
# = 1 for true and 0 for false, as check =
# (check * 131 + got % 1000000007) %
# 1000000007 and prints "30 cases: checksum
# N".


def can_make_equal(nums, k):
    n = len(nums)
    if n <= 1:
        return True
    for target in (1, -1):
        carry = False
        ops = 0
        for i in range(n - 1):
            eff = -nums[i] if carry else nums[i]
            if eff != target:
                ops += 1
                carry = True
            else:
                carry = False
        last = -nums[n - 1] if carry else nums[n - 1]
        if last == target and ops <= k:
            return True
    return False


def main():
    seed = 3576
    check = 0
    for _case in range(30):
        nums = []
        append = nums.append
        for _i in range(100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            append(1 - 2 * ((seed // 65536) % 2))
        got = 1 if can_make_equal(nums, 50000) else 0
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"30 cases: checksum {check}")


if __name__ == "__main__":
    main()
