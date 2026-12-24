#!/usr/bin/env python3
# LeetCode #3469 bench -- Python: the star arm
# (bottom-up DP over the (first, i) state with two
# rolling rows) on 40 random arrays of n = 1000 from
# the LCG, values in 1..1000000 -- n at the constraint
# maximum, so each case runs about n^2/4 DP states.
# The checksum folds in each answer.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3469
    check = 0
    for _case in range(40):
        nums = []
        for _i in range(1000):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000000)
        check = (check * 131 + min_cost(nums)) % 1000000007
    print(f"40 random cases: checksum {check}")


if __name__ == "__main__":
    main()
