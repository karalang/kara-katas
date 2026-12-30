#!/usr/bin/env python3
# Bench for LeetCode #3667: the star arm on
# 20000 cases generated in the loop. The LCG
# seeded 3667 -- state = (state * 1103515245
# + 12345) % 2147483648 -- continues across
# cases, and each case is 100 elements (the
# reported length ceiling), each element
# state % 201 - 100 after one LCG step, so
# values span the whole reported -100..100
# range and sign ties are frequent. Each
# case is sorted by the canonical key
# (abs(x), x) -- absolute value ascending,
# ties to the smaller value -- and every
# output element x folds into the sink as
# check = (check * 131 + (x + 100)) %
# 1000000007. Generation is inside the timed
# region for every implementation. Prints
# "20000 cases: checksum N".
#


def main():
    state = 3667
    check = 0
    for _case in range(20000):
        nums = []
        for _i in range(100):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(state % 201 - 100)
        out = sorted(nums,
                     key=lambda x: (abs(x), x))
        for x in out:
            check = (check * 131 + (x + 100)) \
                % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
