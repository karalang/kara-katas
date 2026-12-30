#!/usr/bin/env python3
# Bench for LeetCode #3689: the star arm on
# 500 cases generated in the loop. The LCG
# seeded 3689 -- state = (state * 1103515245 +
# 12345) % 2147483648 -- continues across
# cases, and each case is 5000 elements, each
# element state % 1000000001 after one LCG
# step, so values span 0..1000000000; one
# further LCG step gives k = 1 + state %
# 100000, spanning 1..100000. Each case
# answers k * (max - min) and the answer x
# folds into the sink as check = (check * 131 +
# x) % 1000000007. Generation is inside the
# timed region for every implementation. Prints
# "500 cases: checksum N".
#

def main():
    state = 3689
    check = 0
    for _case in range(500):
        nums = []
        for _i in range(5000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(state % 1000000001)
        state = (state * 1103515245
                 + 12345) % 2147483648
        k = 1 + state % 100000
        ans = k * (max(nums) - min(nums))
        check = (check * 131 + ans) % 1000000007
    print(f"500 cases: checksum {check}")


if __name__ == "__main__":
    main()
