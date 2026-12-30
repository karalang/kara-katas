#!/usr/bin/env python3
# Bench for LeetCode #3674: the star arm on
# 20000 cases generated in the loop. Each case
# is 100 elements -- the length ceiling. The LCG
# seeded 3674 (state = (state * 1103515245 +
# 12345) % 2147483648) steps once per case and
# continues across cases. When (state / 65536)
# % 4 == 0 every element is the base value
# 1 + state % 100000, so the case already has
# all elements equal; otherwise element i is
# 1 + (state + 37 * i) % 100000, 100 distinct
# values in 1..100000, so the case needs the one
# operation -- 4915 of the 20000 cases are of the
# all-equal kind. Each case runs the full star
# arm: the smallest and largest elements are
# scanned for and compared. Generation is inside
# the timed region for every implementation. The
# sink folds every answer as check = (check *
# 131 + ans) % 1000000007 and prints "20000
# cases: checksum N".
#


MOD = 1000000007


def min_operations(nums):
    if not nums:
        return 0
    return 0 if min(nums) == max(nums) else 1


def main():
    state = 3674
    check = 0
    for _case in range(20000):
        state = (state * 1103515245
                 + 12345) % 2147483648
        base = 1 + state % 100000
        equal = (state // 65536) % 4 == 0
        nums = []
        for i in range(100):
            if equal:
                nums.append(base)
            else:
                nums.append(1 + (state + 37 * i)
                            % 100000)
        ans = min_operations(nums)
        check = (check * 131 + ans) % MOD
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
