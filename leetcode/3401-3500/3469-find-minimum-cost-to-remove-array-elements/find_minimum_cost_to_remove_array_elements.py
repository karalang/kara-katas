#!/usr/bin/env python3
# LeetCode #3469: Find Minimum Cost to Remove Array
# Elements -- Python mirror of the star arm: bottom-up
# DP over the compressed state (first, i) with two
# rolling rows indexed by the leftover position.


def min_cost(nums):
    n = len(nums)
    if n <= 2:
        return max(nums, default=0)
    dp_next = [0] * n
    if n % 2 == 1:
        for first in range(n):
            dp_next[first] = nums[first]
        top = n - 2
    else:
        for first in range(n - 1):
            dp_next[first] = max(nums[first], nums[n - 1])
        top = n - 3
    for i in range(top, 0, -2):
        dp_cur = [0] * n
        for first in range(i):
            a = nums[first]
            b = nums[i]
            c = nums[i + 1]
            cand1 = max(a, b) + dp_next[i + 1]
            cand2 = max(a, c) + dp_next[i]
            cand3 = max(b, c) + dp_next[first]
            dp_cur[first] = min(cand1, cand2, cand3)
        dp_next = dp_cur
    return dp_next[0]


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


# A random case with n in 1..14 (small enough for the
# brute arm's enumeration) and values in 1..1000000,
# within the constraints.
def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 14
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 1000000)
    return seed, nums


def main():
    shown = [
        min_cost([6, 2, 8, 4]),
        min_cost([2, 1, 3, 3]),
        min_cost([5]),
        min_cost([5, 9]),
        min_cost([9, 5]),
        min_cost([1, 2, 3]),
        min_cost([3, 2, 1]),
        min_cost([1, 100, 2, 3]),
        min_cost([100, 1, 1, 1]),
        min_cost([7, 7, 7, 7]),
        min_cost([1, 2, 3, 4, 5]),
        min_cost([5, 4, 3, 2, 1]),
        min_cost([1000000, 1, 1000000]),
        min_cost([2, 1, 3, 3, 2, 1]),
        min_cost([10, 9, 8, 7, 6, 5]),
        min_cost([1, 1000000]),
    ]
    print(" | ".join(str(x) for x in shown))
    # the big case: n = 18 with
    # nums[i] = ((i * 2654435761) % 1000000) + 1; 18
    # keeps the brute arm's enumeration feasible.
    nums = [(i * 2654435761) % 1000000 + 1 for i in range(18)]
    print(f"big case: {min_cost(nums)}")
    # 2000 random cases from the LCG, as random_case
    # above; the checksum folds in each answer.
    seed = 3469
    check = 0
    for _ in range(2000):
        seed, nums = random_case(seed)
        check = fold_check(check, min_cost(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
