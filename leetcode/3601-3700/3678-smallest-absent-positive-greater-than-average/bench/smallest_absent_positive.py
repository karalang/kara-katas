#!/usr/bin/env python3
# Bench for LeetCode #3678: the star arm on
# 20000 cases generated in the loop. Each case
# is 100 elements -- the length ceiling -- with
# values in -100..100, the full value range,
# drawn one per element from the LCG seeded
# 3678, state = (state * 1103515245 + 12345) %
# 2147483648, value = -100 + (state / 65536) %
# 201. Each case runs the full star arm: the Set
# build, the sum, and the membership scan from
# max(1, floor(avg) + 1). Generation is inside
# the timed region for every implementation. The
# sink folds every answer as check = (check *
# 131 + ans) % 1000000007 and prints "20000
# cases: checksum N".
#



MOD = 1000000007


def smallest_absent_positive(nums):
    seen = set(nums)
    candidate = max(1, sum(nums) // len(nums) + 1)
    while candidate in seen:
        candidate += 1
    return candidate


def main():
    state = 3678
    check = 0
    for _case in range(20000):
        nums = []
        for _i in range(100):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(-100
                        + (state // 65536) % 201)
        ans = smallest_absent_positive(nums)
        check = (check * 131 + ans) % MOD
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
