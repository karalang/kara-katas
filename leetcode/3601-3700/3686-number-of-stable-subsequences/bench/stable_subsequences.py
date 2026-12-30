#!/usr/bin/env python3
# Bench for LeetCode #3686: the star arm on
# 200 cases generated in the loop. The LCG
# seeded 3686 -- state = (state * 1103515245 +
# 12345) % 2147483648 -- continues across cases,
# and each case is 5000 elements, each element
# state % 100000 + 1 after one LCG step, so
# values span the full 1..100000 constraint
# range with both parities common. Each case
# counts its stable subsequences by the
# four-state DP over last parity and trailing
# run length, and every answer x folds into the
# sink as check = (check * 131 + x) %
# 1000000007. Generation is inside the timed
# region for every implementation. Prints "200
# cases: checksum N".
#

MOD = 1000000007


def stable_subsequences(nums):
    odd1 = odd2 = even1 = even2 = 0
    for x in nums:
        if x % 2 == 1:
            add1 = (1 + even1 + even2) % MOD
            add2 = odd1
            odd1 = (odd1 + add1) % MOD
            odd2 = (odd2 + add2) % MOD
        else:
            add1 = (1 + odd1 + odd2) % MOD
            add2 = even1
            even1 = (even1 + add1) % MOD
            even2 = (even2 + add2) % MOD
    return (odd1 + odd2 + even1 + even2) % MOD


def main():
    state = 3686
    check = 0
    for _case in range(200):
        nums = []
        for _i in range(5000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(state % 100000 + 1)
        check = (check * 131
                 + stable_subsequences(nums)) \
            % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
