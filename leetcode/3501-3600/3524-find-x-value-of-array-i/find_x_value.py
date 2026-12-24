#!/usr/bin/env python3
# LeetCode #3524: Find X Value of
# Array I -- Python mirror of the star
# arm: a remainder DP over subarrays
# ending at the current position.
# Removing a prefix and a suffix leaves
# exactly a non-empty contiguous
# subarray, so the answer counts
# non-empty subarrays by product
# remainder modulo k. dp[r] counts the
# subarrays ending at the previous
# element with remainder r; extending
# them by x moves each count to
# (r * x) % k, the one-element subarray
# [x] starts at x % k, and the new dp
# is added into the running result.


def find_x_value(nums, k):
    dp = [0] * k
    result = [0] * k
    for x in nums:
        v = x % k
        ndp = [0] * k
        ndp[v] += 1
        for r in range(k):
            ndp[(r * v) % k] += dp[r]
        for r in range(k):
            result[r] += ndp[r]
        dp = ndp
    return result


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    seed, r = next_random(seed)
    k = 1 + r % 5
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 10)
    return seed, nums, k


def big_case():
    seed = 1234567
    nums = []
    for _i in range(50):
        seed, r = next_random(seed)
        nums.append(1 + r % 20)
    return nums


def render(ans):
    return "[" + ", ".join(str(x) for x in ans) + "]"


def fold_answer(check, ans):
    for x in ans:
        check = (check * 131 + x) % 1000000007
    return check


def main():
    cases = [
        ([1, 2, 3, 4, 5], 3),
        ([1, 2, 4, 8, 16, 32], 4),
        ([1, 1, 2, 1, 1], 2),
        ([1], 1),
        ([5], 5),
        ([7], 5),
        ([2, 3], 3),
        ([1, 1, 1], 5),
        ([5, 5, 5], 5),
        ([1000000000], 5),
        ([2, 2, 2, 2], 4),
        ([], 3),
        ([3, 1, 4, 1, 5], 3),
        ([6, 10, 15], 5),
    ]
    shown = [render(find_x_value(nums, k))
             for nums, k in cases]
    print("; ".join(shown))
    print(f"big case: checksum "
          f"{fold_answer(0, find_x_value(big_case(), 5))}")
    # 1000 random cases from the LCG (seed
    # 3524), generated as in random_case.
    seed = 3524
    check = 0
    for _case in range(1000):
        seed, nums, k = random_case(seed)
        check = fold_answer(check,
                            find_x_value(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
