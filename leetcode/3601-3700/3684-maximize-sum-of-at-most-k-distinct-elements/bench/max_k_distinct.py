#!/usr/bin/env python3
# Bench for LeetCode #3684: the star arm on
# 20000 cases generated in the loop. The LCG
# seeded 3684 -- state = (state * 1103515245 +
# 12345) % 2147483648 -- continues across cases,
# and each case is 100 elements (the constraint
# ceiling), each element state % 100 + 1 after
# one LCG step, so values span 1..100 and
# duplicates are frequent. Each case takes its
# 25 largest distinct values in descending order
# -- sort, dedup, reverse, take 25 -- and every
# output element x folds into the sink as check
# = (check * 131 + x) % 1000000007. Generation
# is inside the timed region for every
# implementation. Prints "20000 cases: checksum
# N".
#


def main():
    state = 3684
    check = 0
    for _case in range(20000):
        nums = []
        for _i in range(100):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(state % 100 + 1)
        vals = sorted(nums)
        deduped = []
        for x in vals:
            if not deduped or deduped[-1] != x:
                deduped.append(x)
        deduped.reverse()
        for x in deduped[:25]:
            check = (check * 131 + x) \
                % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
