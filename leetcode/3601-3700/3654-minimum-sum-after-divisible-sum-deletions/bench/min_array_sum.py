#!/usr/bin/env python3
# Bench for LeetCode #3654: the star arm
# on 120 cases generated in the loop.
# Each case has n = 25000 values drawn
# from the LCG seeded 3654 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536 --
# continuing across cases. The first
# draw of a case sets k = 500 + draw %
# 1000, so k varies between 500 and 1499
# and no implementation can specialize
# the remainder operation to a constant
# divisor; each value is then 1 + draw %
# 1000000, which the draw's range caps
# at 32768. Answers land in the
# thousands to tens of thousands: the
# remainder table is small enough to
# stay hot, and the work is the per-
# element remainder and table fall, on
# top of the same generation loop every
# implementation runs. Generation is
# inside the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + ans)
# % 1000000007 and prints "120 cases:
# checksum N".


def min_array_sum(nums, k):
    if k < 1:
        return -1
    dp = [400000000000000] * k
    dp[0] = 0
    cur = 0
    for x in nums:
        cur += x
        r = cur % k
        if dp[r] < cur:
            cur = dp[r]
        dp[r] = cur
    return cur


def main():
    state = 3654
    check = 0
    for _case in range(120):
        state = (state * 1103515245
                 + 12345) % 2147483648
        k = 500 + (state // 65536) % 1000
        nums = []
        for _i in range(25000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(1 + (state // 65536)
                        % 1000000)
        ans = min_array_sum(nums, k)
        check = (check * 131 + ans) \
            % 1000000007
    print(f"120 cases: checksum {check}")


if __name__ == "__main__":
    main()
