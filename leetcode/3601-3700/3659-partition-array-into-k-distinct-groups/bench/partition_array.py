#!/usr/bin/env python3
# Bench for LeetCode #3659: the star
# arm on 120 cases generated in the
# loop. Each case has n = 25000 values
# drawn from the LCG seeded 3659 --
# state = (state * 1103515245 + 12345)
# % 2147483648, draw = state / 65536 --
# continuing across cases. The first
# draw of a case sets k to 500 or 1000
# by its parity, so the group count is
# 50 or 25; each value is then
# 1 + draw % 1000, so a thousand values
# occur about 25 times each and the
# largest frequency lands near 40:
# at k = 500 the answer is true, at
# k = 1000 false, 57 of the 120 true,
# and either way every element is
# counted before the largest frequency
# is compared, so no case exits early.
# The work is the per-element hash-map
# count, on top of the same generation
# loop every implementation runs.
# Generation is inside the timed region
# for every implementation. The sink
# folds every answer's bit as check =
# (check * 131 + bit) % 1000000007 and
# prints "120 cases: checksum N".



def partition_array(nums, k):
    n = len(nums)
    if k < 1 or n == 0 or n % k != 0:
        return False
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    return max(counts.values()) <= n // k


def main():
    state = 3659
    check = 0
    for _case in range(120):
        state = (state * 1103515245
                 + 12345) % 2147483648
        k = 500 if (state // 65536) % 2 == 0 \
            else 1000
        nums = []
        for _i in range(25000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(1 + (state // 65536)
                        % 1000)
        bit = 1 if partition_array(nums, k) else 0
        check = (check * 131 + bit) \
            % 1000000007
    print(f"120 cases: checksum {check}")


if __name__ == "__main__":
    main()
